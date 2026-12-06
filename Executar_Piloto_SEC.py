import argparse
import csv
import hashlib
import json
import os
import platform
import random
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path


BASE = Path(__file__).resolve().parent
QUARTER = "2026q2"
DATASET_ZIP = BASE / f"sec_{QUARTER}.zip"
DATASET_DIR = BASE / f"sec_{QUARTER}"
RUN_DIR = BASE / "piloto_SEC"
SUBMISSIONS = DATASET_DIR / "sub.txt"
USER_AGENT = os.environ.get("SEC_USER_AGENT", "")
SEED = 20261220
SAMPLE_SIZE = 10
ARELLE_VERSION = "2.45.3"
EFM_REPO = Path(tempfile.gettempdir()) / "Arelle-EDGAR"
XULE_REPO = Path(tempfile.gettempdir()) / "Arelle-Xule"
PLUGINS = {
    "efm": Path(os.environ.get(
        "ARELLE_EFM_PLUGIN_DIR", str(EFM_REPO / "validate")
    )),
    "sec_transforms": Path(os.environ.get(
        "ARELLE_SEC_TRANSFORM_PLUGIN_DIR", str(EFM_REPO / "transform")
    )),
    "xule": Path(os.environ.get(
        "ARELLE_XULE_PLUGIN_DIR", str(XULE_REPO / "plugin" / "xule")
    )),
}
PLUGIN_COMMITS = {
    "efm": "4891c4c9889c77af247428ceff4fa7cc52d534ea",
    "xule": "819f102e8d518fb70a2b4c64cee260a4e30e9b49",
}
LOG_DIR = RUN_DIR / "efm_runs"
SEC_REQUEST_INTERVAL = 0.15
SEC_MAX_RETRIES = 3
SEC_RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}
CONTACT_EMAIL_PATTERN = re.compile(r"(?<!\S)[^@\s]+@[^@\s]+\.[^@\s]+(?!\S)")
CONCEPT_TOKEN = r"[A-Za-z][A-Za-z0-9_\-]*(?::[A-Za-z0-9_\-]+)?"
CONCEPT_LIST_PATTERN = re.compile(
    rf"{CONCEPT_TOKEN}(?:,\s+{CONCEPT_TOKEN}){{2,}}"
)
NORMALIZATION_DESCRIPTION = (
    "Compare non-info/debug entries; ignore cid, time, duration, timestamp, "
    "and elapsed fields; normalize paths, set-valued properties (members "
    "sorted) and concept-name enumerations inside messages (items sorted); "
    "retain warning/error/critical and info-result entries."
)


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sec_get(url, timeout=60):
    if not CONTACT_EMAIL_PATTERN.search(USER_AGENT):
        raise RuntimeError(
            "Set SEC_USER_AGENT to an identifying name and valid contact email "
            "(name@domain.tld) before downloading from the SEC."
        )
    for attempt in range(SEC_MAX_RETRIES + 1):
        time.sleep(SEC_REQUEST_INTERVAL)
        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept-Encoding": "identity",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if (
                error.code not in SEC_RETRYABLE_STATUS_CODES
                or attempt == SEC_MAX_RETRIES
            ):
                raise RuntimeError(
                    f"SEC returned HTTP {error.code} for {url}"
                ) from error
            retry_after = error.headers.get("Retry-After") if error.headers else None
            try:
                delay = min(60, max(1, float(retry_after)))
            except (TypeError, ValueError):
                delay = min(30, 2 ** (attempt + 1))
        except urllib.error.URLError as error:
            if attempt == SEC_MAX_RETRIES:
                raise RuntimeError(
                    f"SEC request failed for {url}: {error.reason}"
                ) from error
            delay = min(30, 2 ** (attempt + 1))
        time.sleep(delay)


def ensure_dataset(download=False):
    if not SUBMISSIONS.exists():
        if not DATASET_ZIP.exists():
            if not download:
                raise FileNotFoundError(
                    f"SEC dataset not found: {DATASET_ZIP}. Use --download with "
                    "a valid SEC_USER_AGENT to retrieve it."
                )
            DATASET_ZIP.parent.mkdir(parents=True, exist_ok=True)
            url = (
                "https://www.sec.gov/files/dera/data/"
                f"financial-statement-data-sets/{QUARTER}.zip"
            )
            DATASET_ZIP.write_bytes(sec_get(url, timeout=120))
        if not zipfile.is_zipfile(DATASET_ZIP):
            raise RuntimeError(f"Downloaded dataset is not a valid ZIP: {DATASET_ZIP}")
        DATASET_DIR.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(DATASET_ZIP) as archive:
            archive.extractall(DATASET_DIR)


def eligible_filings():
    with SUBMISSIONS.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    return [
        row
        for row in rows
        if row["form"] == "10-K"
        and row["instance"].strip()
        and row["instance"].lower().endswith((".xml", ".htm", ".html"))
    ]


def select_sample(filings, sample_size, seed):
    selected = list(filings)
    random.Random(seed).shuffle(selected)
    return selected[:sample_size]


def selected_filing_metadata(filings):
    return [
        {
            "index": index,
            "adsh": row["adsh"],
            "cik": row["cik"],
            "company": row["name"],
            "instance": row["instance"],
        }
        for index, row in enumerate(filings, start=1)
    ]


def load_resume_manifest(filings, eligible_count):
    manifest_path = RUN_DIR / "manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"No prior run manifest found in {RUN_DIR}; cannot resume."
        )
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    expected = {
        "quarter": QUARTER,
        "seed": SEED,
        "eligible_filings": eligible_count,
        "sample_size": len(filings),
        "selected_filings": selected_filing_metadata(filings),
        "dataset_sha256": sha256(DATASET_ZIP) if DATASET_ZIP.exists() else None,
    }
    if manifest.get("status") not in {"sampled", "running"}:
        raise RuntimeError(
            "Only an incomplete sampled/running manifest can be resumed."
        )
    for key, value in expected.items():
        if manifest.get(key) != value:
            raise RuntimeError(
                f"Cannot resume because manifest field {key!r} does not match "
                "the requested run."
            )

    entries = manifest.get("filings")
    completed = manifest.get("completed_filings")
    if (
        not isinstance(entries, list)
        or completed != len(entries)
        or completed > len(filings)
    ):
        raise RuntimeError(
            "Cannot resume because the manifest's completed filing count is invalid."
        )

    run_root = RUN_DIR.resolve()
    for index, (entry, row) in enumerate(zip(entries, filings), start=1):
        if entry.get("index") != index or entry.get("adsh") != row["adsh"]:
            raise RuntimeError(
                "Cannot resume because completed filings are not the expected "
                "prefix of the selected sample."
            )
        for key in ("archive", "log1", "log2"):
            relative_path = entry.get(key)
            if not isinstance(relative_path, str):
                raise RuntimeError(
                    f"Cannot resume because filing {index} has no valid {key} path."
                )
            path = (RUN_DIR / relative_path).resolve()
            if not path.is_relative_to(run_root) or not path.is_file():
                raise RuntimeError(
                    f"Cannot resume because a completed filing's {key} is missing "
                    f"or outside the run directory: {relative_path}"
                )
            if key == "archive" and sha256(path) != entry.get("archive_sha256"):
                raise RuntimeError(
                    f"Cannot resume because the archive hash changed: {relative_path}"
                )
    return manifest


def accession_directory(adsh):
    return adsh.replace("-", "")


def download_xbrl_archive(row, filing_dir):
    cik = str(int(row["cik"]))
    accession = accession_directory(row["adsh"])
    base_url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{accession}"
    items = json.loads(sec_get(f"{base_url}/index.json"))["directory"]["item"]
    matches = [
        item["name"]
        for item in items
        if item.get("name", "").lower().endswith("-xbrl.zip")
        and accession.casefold() in item["name"].replace("-", "").casefold()
    ]
    if len(matches) != 1:
        raise RuntimeError(
            f"Expected exactly one XBRL ZIP for {row['adsh']} at {base_url}; "
            f"found {len(matches)}."
        )

    filing_dir.mkdir(parents=True, exist_ok=True)
    archive_path = filing_dir / matches[0]
    archive_path.write_bytes(
        sec_get(f"{base_url}/{matches[0]}", timeout=120)
    )
    if not zipfile.is_zipfile(archive_path):
        raise RuntimeError(f"SEC response is not a valid XBRL ZIP: {archive_path}")
    return archive_path, f"{base_url}/{matches[0]}"


def plugin_commit(repository):
    result = subprocess.run(
        ["git", "-C", str(repository), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip()


def verify_environment():
    version_result = subprocess.run(
        [sys.executable, "-m", "arelle.CntlrCmdLine", "--version"],
        capture_output=True,
        text=True,
        check=True,
    )
    version_output = f"{version_result.stdout}\n{version_result.stderr}".strip()
    if ARELLE_VERSION not in version_output:
        raise RuntimeError(
            f"Expected Arelle {ARELLE_VERSION}, got: {version_output}"
        )

    for name, plugin_dir in PLUGINS.items():
        if not plugin_dir.is_dir():
            raise RuntimeError(f"Required {name} plugin directory not found: {plugin_dir}")

    commits = {
        "efm": plugin_commit(EFM_REPO),
        "xule": plugin_commit(XULE_REPO),
    }
    if commits != PLUGIN_COMMITS:
        raise RuntimeError(
            f"Plugin checkout does not match the recorded commits: {commits}"
        )
    return version_output, commits


def run_arelle(archive, output):
    plugin_list = "|".join(str(path) for path in PLUGINS.values())
    command = [
        sys.executable,
        "-m",
        "arelle.CntlrCmdLine",
        "--plugins",
        plugin_list,
        "--disclosureSystem=efm-blocking",
        "--file",
        str(archive),
        "--validate",
        "--logFile",
        str(output),
        "--logFileMode",
        "w",
    ]
    return subprocess.run(command, capture_output=True, text=True)


def normalized_path(value):
    value = value.replace("\\", "/")
    if "!" in value:
        value = value.rsplit("!", 1)[-1]
    return value.rsplit("/", 1)[-1]


def normalize_set_text(value):
    stripped = value.strip()
    if stripped.startswith("{") and stripped.endswith("}"):
        items = [item.strip() for item in stripped[1:-1].split(",") if item.strip()]
        if items:
            return "{" + ", ".join(sorted(items)) + "}"
    return value


def normalize_enumeration_lists(text):
    """Sort concept-name lists that some rules emit in nondeterministic order."""

    def sort_items(match):
        items = re.split(r",\s+", match.group(0))
        concept_like = all(
            any(character.isupper() for character in item[1:]) or ":" in item
            for item in items
        )
        if not concept_like:
            return match.group(0)
        return ", ".join(sorted(items))

    return CONCEPT_LIST_PATTERN.sub(sort_items, text)


def normalize_property_value(name, value):
    if name.casefold() in {
        "file", "path", "href", "filename", "filing_url", "url"
    }:
        return normalized_path(value)
    return normalize_set_text(value)


def properties(element):
    values = []
    for prop in element.findall(".//property"):
        name = prop.attrib.get("name", "")
        if name.casefold() in {"cid", "time", "duration", "timestamp", "elapsed"}:
            continue
        values.append((name, normalize_property_value(
            name, prop.attrib.get("value", "")
        )))
    return tuple(sorted(values))


def canonical_entries(path):
    root = ET.parse(path).getroot()
    entries = []
    volatile_values = {"cid", "time", "duration", "timestamp", "elapsed"}
    for entry in root.findall("entry"):
        level = entry.attrib.get("level", "")
        if level in {"info", "debug"}:
            continue
        message = entry.find("message")
        message_text = " ".join((message.text or "").split()) if message is not None else ""
        for root_path in (str(RUN_DIR), str(RUN_DIR).replace("\\", "/")):
            message_text = message_text.replace(root_path, "<pilot>")
        message_text = normalize_enumeration_lists(message_text)
        message_attributes = ()
        if message is not None:
            message_attributes = tuple(sorted(
                (name, normalize_property_value(name, value))
                for name, value in message.attrib.items()
                if name.casefold() not in volatile_values
            ))
        refs = []
        for ref in entry.findall("ref"):
            href = ref.attrib.get("href", "")
            fragment = f"#{href.split('#', 1)[1]}" if "#" in href else ""
            refs.append((
                normalized_path(href.split("#", 1)[0]) + fragment,
                ref.attrib.get("sourceLine", ""),
                properties(ref),
            ))
        entries.append((
            entry.attrib.get("code", ""),
            level,
            message_text,
            message_attributes,
            tuple(sorted(refs)),
        ))
    return tuple(sorted(entries))


def canonicalize_log(path):
    if not path.exists():
        return None
    payload = json.dumps(
        canonical_entries(path), ensure_ascii=False, sort_keys=True
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def issue_summary(path):
    root = ET.parse(path).getroot()
    counts = {}
    for entry in root.findall("entry"):
        level = entry.attrib.get("level", "")
        if level in {"warning", "error", "critical"}:
            code = entry.attrib.get("code", "")
            counts[f"{level}:{code}"] = counts.get(f"{level}:{code}", 0) + 1
    return {
        "issue_count": sum(counts.values()),
        "issues_by_level_and_code": dict(sorted(counts.items())),
    }


def log_capabilities(path):
    root = ET.parse(path).getroot()
    messages = [
        " ".join((entry.findtext("message") or "").split())
        for entry in root.findall("entry")
    ]
    joined = "\n".join(messages)
    return {
        "efm_activated": "Activation of plug-in Validate EFM successful" in joined,
        "sec_transforms_activated": (
            "Activation of plug-in SEC Inline Transforms successful" in joined
        ),
        "xule_activated": (
            "Activation of plug-in XBRL rule processor (xule) successful" in joined
        ),
        "dqcrt_activity_recorded": "DQCRT checks" in joined,
    }


def write_manifest(manifest):
    (RUN_DIR / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def coding_occurrences(manifest):
    seen = {}
    included_properties = {
        "axis", "contextref", "decimals", "dimension", "enddate", "entity",
        "explicitmember", "file", "instant", "line", "measure", "member",
        "name", "namespace", "precision", "qname", "scheme", "startdate",
        "unitref", "xsi:nil",
    }

    for filing in manifest["filings"]:
        log_path = RUN_DIR / filing["log1"]
        root = ET.parse(log_path).getroot()
        for entry in root.findall("entry"):
            severity = entry.attrib.get("level", "")
            if severity not in {"warning", "error", "critical"}:
                continue

            code = entry.attrib.get("code", "")
            message = entry.find("message")
            message_text = " ".join(
                (message.text or "").split()
            ) if message is not None else ""
            message_attributes = message.attrib if message is not None else {}
            for root_path in (
                str(RUN_DIR),
                str(RUN_DIR).replace("\\", "/"),
            ):
                message_text = message_text.replace(root_path, "<pilot>")

            refs = entry.findall("ref") or [None]
            for ref in refs:
                ref_properties = {}
                if ref is not None:
                    for prop in ref.findall(".//property"):
                        name = prop.attrib.get("name", "")
                        if name.casefold() in included_properties:
                            ref_properties[name] = prop.attrib.get("value", "")

                href = ref.attrib.get("href", "") if ref is not None else ""
                file_name = (
                    ref_properties.get("file")
                    or normalized_path(href.split("#", 1)[0])
                    or message_attributes.get("file", "")
                )
                fragment = href.split("#", 1)[1] if "#" in href else ""
                source_line = (
                    (ref.attrib.get("sourceLine", "") if ref is not None else "")
                    or ref_properties.get("line", "")
                    or message_attributes.get("line", "")
                )
                rule_concept = message_attributes.get("element", "")
                fact_concept = (
                    ref_properties.get("QName")
                    or message_attributes.get("value", "")
                )
                context_ref = (
                    ref_properties.get("contextRef")
                    or message_attributes.get("contextID", "")
                )
                unit_ref = (
                    ref_properties.get("unitRef")
                    or message_attributes.get("unitID", "")
                )
                key = (
                    filing["adsh"],
                    code,
                    rule_concept,
                    fact_concept,
                    file_name,
                    source_line,
                    fragment,
                    context_ref,
                    unit_ref,
                )
                if key in seen:
                    continue

                safe_attributes = {
                    name: value
                    for name, value in message_attributes.items()
                    if name.casefold() not in {
                        "cid", "edgarmessagenumericid", "elements", "filing_url"
                    }
                }
                reported_group_size = (
                    message_attributes.get("countEligible")
                    or message_attributes.get("countUnreferenced")
                    or message_attributes.get("count", "")
                )
                seen[key] = {
                    "adsh": filing["adsh"],
                    "message_code": code,
                    "severity": severity,
                    "rule_concept": rule_concept,
                    "fact_concept": fact_concept,
                    "file": file_name,
                    "line": source_line,
                    "fragment": fragment,
                    "context_ref": context_ref,
                    "unit_ref": unit_ref,
                    "reported_group_size": reported_group_size,
                    "message": message_text,
                    "message_metadata": json.dumps(
                        safe_attributes, ensure_ascii=False, sort_keys=True
                    ),
                    "reference_properties": json.dumps(
                        ref_properties, ensure_ascii=False, sort_keys=True
                    ),
                }

    records = []
    for index, key in enumerate(sorted(seen), start=1):
        record = {"occurrence_id": f"OBS-{index:03d}", **seen[key]}
        records.append(record)
    return records


def export_coding_sheets():
    manifest_path = RUN_DIR / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("status") != "completed":
        raise RuntimeError("Only a completed run can produce coding sheets.")

    records = coding_occurrences(manifest)
    columns = [
        "occurrence_id", "adsh", "message_code", "severity", "rule_concept",
        "fact_concept", "file", "line", "fragment", "context_ref", "unit_ref",
        "reported_group_size", "message", "message_metadata",
        "reference_properties", "classification", "rationale",
    ]
    sheet_paths = {}
    for coder, seed in (("A", 20261126), ("B", 20261127)):
        shuffled = records.copy()
        random.Random(seed).shuffle(shuffled)
        prefix = "pilot" if RUN_DIR.name == "piloto_SEC" else "main"
        path = RUN_DIR / f"coding_{prefix}_coder_{coder}.csv"
        with path.open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=columns)
            writer.writeheader()
            for record in shuffled:
                writer.writerow({**record, "classification": "", "rationale": ""})
        sheet_paths[f"coder_{coder}"] = {
            "path": str(path.relative_to(RUN_DIR)),
            "sha256": sha256(path),
            "rows": len(records),
        }

    by_code = {}
    for record in records:
        code = record["message_code"]
        by_code[code] = by_code.get(code, 0) + 1
    manifest["coding_observations"] = len(records)
    manifest["coding_observations_by_code"] = dict(sorted(by_code.items()))
    manifest["coding_sheets"] = sheet_paths
    guide_path = BASE / "Guia_Codificador_XBRL_v0.1.md"
    crosswalk_path = BASE / "Codebook_Classificacao_XBRL_v0.1.md"
    for path in (guide_path, crosswalk_path):
        if not path.is_file():
            raise RuntimeError(f"Coding reference not found: {path}")
    manifest["coding_codebook"] = {
        "path": os.path.relpath(guide_path, RUN_DIR),
        "sha256": sha256(guide_path),
        "status": "coder-facing guide; provisional",
    }
    manifest["provisional_crosswalk"] = {
        "path": os.path.relpath(crosswalk_path, RUN_DIR),
        "sha256": sha256(crosswalk_path),
        "status": "do not share before independent coding",
    }
    manifest["coding_unit"] = (
        "One referenced fact/schema occurrence, deduplicated by accession, "
        "message code, rule concept, fact concept, file, line, fragment, "
        "context, and unit. Duplicate alerts for the same key are retained once."
    )
    write_manifest(manifest)
    print(json.dumps({
        "observations": len(records),
        "observations_by_code": dict(sorted(by_code.items())),
        "sheets": sheet_paths,
    }, ensure_ascii=False, indent=2))


def configure_run(args):
    global QUARTER, DATASET_ZIP, DATASET_DIR, RUN_DIR, SUBMISSIONS
    global SEED, SAMPLE_SIZE, LOG_DIR

    quarter = args.quarter.casefold()
    if (
        len(quarter) != 6
        or not quarter[:4].isdigit()
        or quarter[4] != "q"
        or quarter[5] not in "1234"
    ):
        raise ValueError("Quarter must use the format YYYYqN, for example 2026q1.")
    if args.sample_size < 1:
        raise ValueError("--sample-size must be greater than zero.")

    QUARTER = quarter
    DATASET_ZIP = BASE / f"sec_{QUARTER}.zip"
    DATASET_DIR = BASE / f"sec_{QUARTER}"
    SUBMISSIONS = DATASET_DIR / "sub.txt"
    SEED = args.seed
    SAMPLE_SIZE = args.sample_size

    if args.output_dir:
        output_dir = Path(args.output_dir)
        RUN_DIR = (output_dir if output_dir.is_absolute() else BASE / output_dir).resolve()
    elif QUARTER == "2026q2" and SAMPLE_SIZE == 10 and SEED == 20261220:
        RUN_DIR = BASE / "piloto_SEC"
    else:
        RUN_DIR = BASE / "amostra_principal_SEC"
    if RUN_DIR == BASE:
        raise ValueError("--output-dir cannot be the workspace root.")
    LOG_DIR = RUN_DIR / "efm_runs"


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Select and validate SEC 10-K XBRL filing packages."
    )
    parser.add_argument("--quarter", default=QUARTER, help="SEC quarter, e.g. 2026q1.")
    parser.add_argument("--sample-size", type=int, default=SAMPLE_SIZE)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--output-dir", help="Run output directory (relative to workspace or absolute).")
    parser.add_argument(
        "--download",
        action="store_true",
        help="Download missing SEC data/packages using SEC_USER_AGENT.",
    )
    parser.add_argument(
        "--plan-only",
        action="store_true",
        help="Print the reproducible sample without downloading or validating filings.",
    )
    run_actions = parser.add_mutually_exclusive_group()
    run_actions.add_argument(
        "--overwrite-run",
        action="store_true",
        help="Replace a prior run manifest and logs in the selected output directory.",
    )
    run_actions.add_argument(
        "--resume-run",
        action="store_true",
        help="Continue an incomplete run after validating its manifest and artifacts.",
    )
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--recanonicalize", action="store_true")
    actions.add_argument("--export-coding-sheets", action="store_true")
    return parser.parse_args()


def main(args):
    ensure_dataset(args.download)
    filings = eligible_filings()
    eligible_count = len(filings)
    if eligible_count < SAMPLE_SIZE:
        raise RuntimeError(
            f"Requested {SAMPLE_SIZE} filings, but only {eligible_count} "
            f"eligible 10-K filings exist in {QUARTER}."
        )
    filings = select_sample(filings, SAMPLE_SIZE, SEED)
    if args.plan_only:
        print(json.dumps({
            "quarter": QUARTER,
            "seed": SEED,
            "eligible_filings": eligible_count,
            "sample_size": len(filings),
            "sample": [
                {
                    "adsh": row["adsh"],
                    "cik": row["cik"],
                    "company": row["name"],
                    "instance": row["instance"],
                }
                for row in filings
            ],
        }, ensure_ascii=False, indent=2))
        return

    RUN_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    manifest_path = RUN_DIR / "manifest.json"
    if args.resume_run:
        manifest = load_resume_manifest(filings, eligible_count)
        version_output, commits = verify_environment()
        if (
            manifest.get("arelle_version_output") != version_output
            or manifest.get("python_version") != platform.python_version()
            or manifest.get("plugin_commits") != commits
        ):
            raise RuntimeError(
                "Cannot resume because the Arelle, Python, or plugin versions "
                "differ from the previous run."
            )
        manifest["status"] = "running"
        manifest.pop("last_error", None)
    else:
        if (
            RUN_DIR != BASE / "piloto_SEC"
            and manifest_path.exists()
            and not args.overwrite_run
        ):
            raise FileExistsError(
                f"Run manifest already exists in {RUN_DIR}; choose another "
                "output directory, pass --overwrite-run, or use --resume-run."
            )
        manifest = {
            "quarter": QUARTER,
            "seed": SEED,
            "eligible_filings": eligible_count,
            "sample_size": len(filings),
            "selected_filings": selected_filing_metadata(filings),
            "dataset_sha256": sha256(DATASET_ZIP) if DATASET_ZIP.exists() else None,
            "status": "sampled",
            "validation": "SEC EFM blocking with SEC Inline Transforms and Xule/DQCRT",
            "arelle_version": ARELLE_VERSION,
            "normalization": NORMALIZATION_DESCRIPTION,
            "completed_filings": 0,
            "filings": [],
        }
        write_manifest(manifest)
        version_output, commits = verify_environment()
        manifest.update({
            "status": "running",
            "arelle_version_output": version_output,
            "python_version": platform.python_version(),
            "plugin_commits": commits,
            "plugin_directories": {
                name: str(path) for name, path in PLUGINS.items()
            },
        })
    write_manifest(manifest)

    for index, row in enumerate(filings, start=1):
        if index <= manifest["completed_filings"]:
            continue
        index_tag = f"{index:02d}" if RUN_DIR == BASE / "piloto_SEC" else f"{index:03d}"
        filing_dir = RUN_DIR / f"{index_tag}_{row['adsh'].replace('-', '_')}"
        accession = row["adsh"].replace("-", "")
        archives = [
            path for path in filing_dir.glob("*-xbrl.zip")
            if path.name.replace("-", "").startswith(accession)
        ]
        source_url = None
        if not archives and args.download:
            try:
                archive, source_url = download_xbrl_archive(row, filing_dir)
            except RuntimeError as error:
                manifest["last_error"] = {
                    "index": index,
                    "adsh": row["adsh"],
                    "error": str(error),
                }
                write_manifest(manifest)
                raise
            archives = [archive]
        if len(archives) != 1:
            raise RuntimeError(
                f"Expected exactly one XBRL ZIP for {row['adsh']} in "
                f"{filing_dir}; found {len(archives)}. Use --download with a "
                "valid SEC_USER_AGENT to retrieve missing packages."
            )
        archive = archives[0]
        log_a = LOG_DIR / f"{index_tag}_{row['adsh'].replace('-', '_')}.run1.xml"
        log_b = LOG_DIR / f"{index_tag}_{row['adsh'].replace('-', '_')}.run2.xml"
        result_a = run_arelle(archive, log_a)
        result_b = run_arelle(archive, log_b)
        if not log_a.is_file() or not log_b.is_file():
            raise RuntimeError(f"Arelle did not produce both logs for {row['adsh']}.")

        caps_a = log_capabilities(log_a)
        caps_b = log_capabilities(log_b)
        required_capabilities = (
            "efm_activated",
            "sec_transforms_activated",
            "xule_activated",
        )
        if not all(caps_a[name] and caps_b[name] for name in required_capabilities):
            raise RuntimeError(
                f"Required validation plugin did not activate for {row['adsh']}: "
                f"run1={caps_a}, run2={caps_b}"
            )

        entry = {
            "index": index,
            "adsh": row["adsh"],
            "cik": row["cik"],
            "company": row["name"],
            "instance": row["instance"],
            "archive": str(archive.relative_to(RUN_DIR)),
            "archive_source_url": source_url,
            "archive_sha256": sha256(archive),
            "log1": str(log_a.relative_to(RUN_DIR)),
            "log2": str(log_b.relative_to(RUN_DIR)),
            "log1_canonical_sha256": canonicalize_log(log_a),
            "log2_canonical_sha256": canonicalize_log(log_b),
            "run1_returncode": result_a.returncode,
            "run2_returncode": result_b.returncode,
            "run1_capabilities": caps_a,
            "run2_capabilities": caps_b,
            "run1_issues": issue_summary(log_a),
            "run2_issues": issue_summary(log_b),
            "deterministic_normalized": (
                canonicalize_log(log_a) is not None
                and canonicalize_log(log_a) == canonicalize_log(log_b)
            ),
        }
        manifest["filings"].append(entry)
        manifest["completed_filings"] = len(manifest["filings"])
        write_manifest(manifest)
        time.sleep(0.2)

    manifest["status"] = "completed"
    manifest["deterministic_filings"] = sum(
        filing["deterministic_normalized"] for filing in manifest["filings"]
    )
    manifest["dqcrt_runs"] = sum(
        capability["dqcrt_activity_recorded"]
        for filing in manifest["filings"]
        for capability in (
            filing["run1_capabilities"], filing["run2_capabilities"]
        )
    )
    write_manifest(manifest)
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


def recanonicalize_existing_manifest():
    manifest_path = RUN_DIR / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("status") != "completed":
        raise RuntimeError("Only a completed run can be recanonicalized.")
    manifest["normalization"] = NORMALIZATION_DESCRIPTION
    for filing in manifest["filings"]:
        log_a = RUN_DIR / filing["log1"]
        log_b = RUN_DIR / filing["log2"]
        filing["log1_canonical_sha256"] = canonicalize_log(log_a)
        filing["log2_canonical_sha256"] = canonicalize_log(log_b)
        filing["deterministic_normalized"] = (
            filing["log1_canonical_sha256"] is not None
            and filing["log1_canonical_sha256"] == filing["log2_canonical_sha256"]
        )
    manifest["deterministic_filings"] = sum(
        filing["deterministic_normalized"] for filing in manifest["filings"]
    )
    write_manifest(manifest)
    print(json.dumps({
        "status": manifest["status"],
        "deterministic_filings": manifest["deterministic_filings"],
        "sample_size": manifest["sample_size"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    arguments = parse_arguments()
    configure_run(arguments)
    if arguments.recanonicalize:
        recanonicalize_existing_manifest()
    elif arguments.export_coding_sheets:
        export_coding_sheets()
    else:
        main(arguments)
