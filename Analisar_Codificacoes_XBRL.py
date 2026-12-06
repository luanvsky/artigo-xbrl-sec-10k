"""Analyze XBRL coding sheets and compute agreement and class frequencies."""

import argparse
import csv
import json
import math
import random
import statistics
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
PILOT_DIR = BASE / "piloto_SEC"
MAIN_DIR = BASE / "amostra_principal_SEC"

CLASSES = [
    "ESTRUTURA_SCHEMA",
    "IXBRL_EXIBICAO",
    "TAXONOMIA_CONCEITO",
    "TIPO_FORMATO",
    "CALCULO",
    "FORMULA",
    "DIMENSIONAL",
    "EXTENSAO",
    "REGRA_SEMANTICA",
    "CONSISTENCIA",
    "NAO_CLASSIFICAVEL",
]
BOOTSTRAP_SEED = 20261220


def sniff_delimiter(path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        header = handle.readline()
    return ";" if header.count(";") > header.count(",") else ","


def read_sheet(path):
    delimiter = sniff_delimiter(path)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle, delimiter=delimiter))


def normalized_classification(row):
    return (row.get("classification") or "").strip().upper()


def sheet_by_occurrence(path):
    rows = read_sheet(path)
    mapping = {}
    duplicates = []
    unknown = []
    for row in rows:
        occurrence_id = (row.get("occurrence_id") or "").strip()
        if not occurrence_id:
            continue
        if occurrence_id in mapping:
            duplicates.append(occurrence_id)
        label = normalized_classification(row)
        if label and label not in CLASSES:
            unknown.append({"occurrence_id": occurrence_id, "classification": label})
        mapping[occurrence_id] = {
            "classification": label,
            "rationale": (row.get("rationale") or "").strip(),
            "message_code": (row.get("message_code") or "").strip(),
        }
    return mapping, duplicates, unknown


def cohen_kappa(pairs):
    total = len(pairs)
    if not total:
        raise ValueError("No matched pairs to evaluate.")
    observed = sum(1 for left, right in pairs if left == right) / total
    left_counts = Counter(left for left, _ in pairs)
    right_counts = Counter(right for _, right in pairs)
    expected = sum(
        (left_counts[label] / total) * (right_counts[label] / total)
        for label in set(left_counts) | set(right_counts)
    )
    if math.isclose(expected, 1.0):
        kappa = 1.0 if math.isclose(observed, 1.0) else 0.0
    else:
        kappa = (observed - expected) / (1 - expected)
    return {"agreement": observed, "expected_agreement": expected, "kappa": kappa}


def bootstrap_kappa_ci(pairs, iterations=2000, confidence=0.95):
    rng = random.Random(BOOTSTRAP_SEED)
    total = len(pairs)
    estimates = []
    for _ in range(iterations):
        sample = [pairs[rng.randrange(total)] for _ in range(total)]
        if len({label for pair in sample for label in pair}) == 1:
            estimates.append(1.0)
            continue
        estimates.append(cohen_kappa(sample)["kappa"])
    estimates.sort()
    lower_index = int((1 - confidence) / 2 * (iterations - 1))
    upper_index = int((1 + confidence) / 2 * (iterations - 1))
    return {"lower": estimates[lower_index], "upper": estimates[upper_index]}


def wilson_interval(successes, total, z=1.959963984540054):
    if not total:
        return {"lower": None, "upper": None}
    proportion = successes / total
    denominator = 1 + z * z / total
    center = (proportion + z * z / (2 * total)) / denominator
    margin = (
        z
        * math.sqrt(proportion * (1 - proportion) / total + z * z / (4 * total * total))
        / denominator
    )
    return {
        "lower": max(0.0, center - margin),
        "upper": min(1.0, center + margin),
    }


def cluster_bootstrap_share(by_filing, classes, iterations=2000, confidence=0.95):
    """Interval for each class share, resampling filings to respect clustering."""
    rng = random.Random(BOOTSTRAP_SEED)
    filing_ids = sorted(by_filing)
    if not filing_ids:
        return {}
    estimates = {label: [] for label in classes}
    for _ in range(iterations):
        sample = [filing_ids[rng.randrange(len(filing_ids))] for _ in filing_ids]
        totals = Counter()
        grand_total = 0
        for filing_id in sample:
            for label, count in by_filing[filing_id].items():
                totals[label] += count
                grand_total += count
        for label in classes:
            estimates[label].append(totals[label] / grand_total if grand_total else 0.0)
    intervals = {}
    lower_index = int((1 - confidence) / 2 * (iterations - 1))
    upper_index = int((1 + confidence) / 2 * (iterations - 1))
    for label in classes:
        values = sorted(estimates[label])
        intervals[label] = {"lower": values[lower_index], "upper": values[upper_index]}
    return intervals


def cross_tabulation(pairs):
    table = Counter(pairs)
    return [
        {"coder_a": left, "coder_b": right, "count": count}
        for (left, right), count in sorted(table.items(), key=lambda item: -item[1])
    ]


def pilot_report(coder_a_path, coder_b_path):
    coder_a, duplicates_a, unknown_a = sheet_by_occurrence(coder_a_path)
    coder_b, duplicates_b, unknown_b = sheet_by_occurrence(coder_b_path)

    shared = sorted(set(coder_a) & set(coder_b))
    pairs = []
    identical_rationale = 0
    for occurrence_id in shared:
        record_a = coder_a[occurrence_id]
        record_b = coder_b[occurrence_id]
        if not record_a["classification"] or not record_b["classification"]:
            continue
        pairs.append((record_a["classification"], record_b["classification"]))
        if record_a["rationale"] and record_a["rationale"] == record_b["rationale"]:
            identical_rationale += 1

    if not pairs:
        raise RuntimeError("No rows have classifications from both coders.")

    kappa = cohen_kappa(pairs)
    interval = bootstrap_kappa_ci(pairs)
    identical_ratio = identical_rationale / len(pairs)

    by_code = defaultdict(set)
    for mapping in (coder_a, coder_b):
        for record in mapping.values():
            if record["message_code"] and record["classification"]:
                by_code[record["message_code"]].add(record["classification"])
    inconsistent_codes = {
        code: sorted(labels) for code, labels in by_code.items() if len(labels) > 1
    }

    return {
        "coder_a_rows": len(coder_a),
        "coder_b_rows": len(coder_b),
        "matched_rows": len(shared),
        "classified_pairs": len(pairs),
        "duplicate_ids": {"coder_a": duplicates_a, "coder_b": duplicates_b},
        "unknown_labels": {"coder_a": unknown_a, "coder_b": unknown_b},
        "agreement": kappa["agreement"],
        "expected_agreement": kappa["expected_agreement"],
        "kappa": kappa["kappa"],
        "kappa_ci_95": interval,
        "cross_tabulation": cross_tabulation(pairs),
        "identical_rationale_rows": identical_rationale,
        "identical_rationale_ratio": identical_ratio,
        "independent_coding_plausible": identical_ratio < 0.9,
        "message_codes_with_multiple_classes": inconsistent_codes,
        "distribution": {
            label: Counter(
                (coder_a[i]["classification"] for i in shared if coder_a[i]["classification"])
            ).get(label, 0)
            for label in CLASSES
        },
    }


def load_main_occurrences():
    import Executar_Piloto_SEC as runner

    args = argparse.Namespace(
        quarter="2026q1",
        sample_size=100,
        seed=20261220,
        output_dir="amostra_principal_SEC",
    )
    runner.configure_run(args)
    manifest = json.loads((MAIN_DIR / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("status") != "completed":
        raise RuntimeError("The main sample run is not completed.")
    return runner.coding_occurrences(manifest)


def export_code_sheets(output_dir=MAIN_DIR, example_limit=600):
    occurrences = load_main_occurrences()
    by_code = {}
    for record in occurrences:
        code = record["message_code"]
        entry = by_code.setdefault(
            code,
            {
                "count": 0,
                "filings": set(),
                "example_message": record["message"],
                "severities": Counter(),
            },
        )
        entry["count"] += 1
        entry["filings"].add(record["adsh"])
        entry["severities"][record["severity"]] += 1

    rows = []
    for code, entry in sorted(by_code.items(), key=lambda item: -item[1]["count"]):
        message = " ".join(entry["example_message"].split())
        if len(message) > example_limit:
            message = message[:example_limit].rstrip() + "..."
        rows.append(
            {
                "message_code": code,
                "occurrences": entry["count"],
                "filings": len(entry["filings"]),
                "severity_mix": "; ".join(
                    f"{name}={count}" for name, count in sorted(entry["severities"].items())
                ),
                "example_message": message,
                "classification": "",
                "rationale": "",
            }
        )
    columns = [
        "message_code", "occurrences", "filings", "severity_mix",
        "example_message", "classification", "rationale",
    ]
    written = {}
    for coder in ("A", "B"):
        ordered = rows.copy()
        random.Random(BOOTSTRAP_SEED).shuffle(ordered)
        path = Path(output_dir) / f"coding_main_codes_coder_{coder}.csv"
        with path.open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=columns, delimiter=";")
            writer.writeheader()
            for row in ordered:
                writer.writerow(row)
        written[f"coder_{coder}"] = {"path": str(path), "rows": len(ordered)}
    return {"distinct_codes": len(rows), "occurrences": len(occurrences), "sheets": written}


def code_sheet_mapping(path):
    """Read a code-level sheet keyed by message_code."""
    rows = read_sheet(path)
    mapping = {}
    duplicates = []
    unknown = []
    for row in rows:
        code = (row.get("message_code") or "").strip()
        if not code:
            continue
        if code in mapping:
            duplicates.append(code)
        label = normalized_classification(row)
        if label and label not in CLASSES:
            unknown.append({"message_code": code, "classification": label})
        mapping[code] = {
            "classification": label,
            "rationale": (row.get("rationale") or "").strip(),
        }
    return mapping, duplicates, unknown


def analyze_main(code_sheet_path, label_source="coder_A"):
    occurrences = load_main_occurrences()
    mapping, duplicates, unknown = code_sheet_mapping(code_sheet_path)
    code_class = {
        code: record["classification"]
        for code, record in mapping.items()
        if record["classification"]
    }
    missing_codes = sorted({r["message_code"] for r in occurrences} - set(code_class))

    classified = []
    unclassified = []
    for record in occurrences:
        label = code_class.get(record["message_code"], "")
        if label in CLASSES:
            classified.append((record, label))
        else:
            unclassified.append(record)

    by_class = Counter(label for _, label in classified)
    total = len(classified)
    by_filing = defaultdict(Counter)
    filings_by_class = defaultdict(set)
    filings = set()
    for record, label in classified:
        by_filing[record["adsh"]][label] += 1
        filings_by_class[label].add(record["adsh"])
        filings.add(record["adsh"])

    intervals = cluster_bootstrap_share(by_filing, CLASSES)
    filing_total = len(filings)
    results = []
    for label in CLASSES:
        count = by_class.get(label, 0)
        affected = len(filings_by_class[label])
        results.append({
            "class": label,
            "occurrences": count,
            "share": count / total if total else None,
            "share_ci_95": intervals.get(label),
            "filings_with_class": affected,
            "filing_prevalence": affected / filing_total if filing_total else None,
            "filing_prevalence_ci_95": wilson_interval(affected, filing_total),
        })

    top_codes = Counter(r["message_code"] for r, _ in classified).most_common(10)
    return {
        "label_source": label_source,
        "total_occurrences": len(occurrences),
        "classified_occurrences": total,
        "unclassified_occurrences": len(unclassified),
        "message_codes_missing": missing_codes,
        "sheets": {"path": str(code_sheet_path), "duplicates": duplicates, "unknown": unknown},
        "filings_with_occurrences": filing_total,
        "classes": results,
        "top_message_codes": [{"code": code, "occurrences": count} for code, count in top_codes],
        "deterministic_note": "Frequency intervals use a cluster bootstrap by filing.",
    }


def code_agreement(sheet_a_path, sheet_b_path):
    coder_a, duplicates_a, unknown_a = code_sheet_mapping(sheet_a_path)
    coder_b, duplicates_b, unknown_b = code_sheet_mapping(sheet_b_path)

    shared = sorted(set(coder_a) & set(coder_b))
    pairs = []
    identical_rationale = 0
    disagreements = []
    for code in shared:
        record_a = coder_a[code]
        record_b = coder_b[code]
        if not record_a["classification"] or not record_b["classification"]:
            continue
        pairs.append((record_a["classification"], record_b["classification"]))
        if record_a["rationale"] and record_a["rationale"] == record_b["rationale"]:
            identical_rationale += 1
        if record_a["classification"] != record_b["classification"]:
            disagreements.append({
                "message_code": code,
                "coder_a": record_a["classification"],
                "coder_b": record_b["classification"],
                "rationale_a": record_a["rationale"],
                "rationale_b": record_b["rationale"],
            })

    if not pairs:
        raise RuntimeError("No code has classifications from both coders.")

    kappa = cohen_kappa(pairs)
    interval = bootstrap_kappa_ci(pairs)
    total = len(pairs)
    labels = sorted({label for pair in pairs for label in pair})
    expected_by_chance = {}
    left_counts = Counter(a for a, _ in pairs)
    right_counts = Counter(b for _, b in pairs)
    for label in labels:
        expected_by_chance[label] = (
            left_counts[label] / total * right_counts[label] / total
        )

    return {
        "matched_codes": total,
        "codes_only_in_a": sorted(set(coder_a) - set(coder_b)),
        "codes_only_in_b": sorted(set(coder_b) - set(coder_a)),
        "duplicate_codes": {"coder_a": duplicates_a, "coder_b": duplicates_b},
        "invalid_labels": {"coder_a": unknown_a, "coder_b": unknown_b},
        "agreement": kappa["agreement"],
        "expected_agreement": kappa["expected_agreement"],
        "kappa": kappa["kappa"],
        "kappa_ci_95": interval,
        "agreed_codes": total - len(disagreements),
        "disagreement_count": len(disagreements),
        "disagreements": disagreements,
        "identical_rationale_rows": identical_rationale,
        "identical_rationale_ratio": identical_rationale / total,
        "independent_coding_plausible": identical_rationale / total < 0.9,
        "observed_by_class": {
            label: {"coder_a": left_counts[label], "coder_b": right_counts[label]}
            for label in labels
        },
        "chance_share_by_class": expected_by_chance,
        "cross_tabulation": cross_tabulation(pairs),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Analyze XBRL coding sheets (agreement and class frequencies)."
    )
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument("--pilot", action="store_true", help="Agreement analysis of pilot sheets.")
    actions.add_argument("--export-codes", action="store_true", help="Export code-level sheets for the main sample.")
    actions.add_argument("--analyze-main", metavar="SHEET", help="Apply a filled code-level sheet to the main sample.")
    actions.add_argument(
        "--code-agreement",
        action="store_true",
        help="Cohen's kappa between the two code-level sheets of the main sample.",
    )
    parser.add_argument("--output", help="Write the JSON report to this path.")
    args = parser.parse_args()

    if args.pilot:
        report = pilot_report(
            PILOT_DIR / "coding_pilot_coder_A.csv",
            PILOT_DIR / "coding_pilot_coder_B.csv",
        )
        default_output = PILOT_DIR / "analise_piloto_A_vs_B.json"
    elif args.code_agreement:
        report = code_agreement(
            MAIN_DIR / "coding_main_codes_coder_A.csv",
            MAIN_DIR / "coding_main_codes_coder_B.csv",
        )
        default_output = MAIN_DIR / "analise_concordancia_codigos.json"
    elif args.export_codes:
        report = export_code_sheets()
        default_output = MAIN_DIR / "coding_main_codes_export.json"
    else:
        report = analyze_main(Path(args.analyze_main))
        default_output = MAIN_DIR / "resultados_amostra_principal.json"

    output = Path(args.output) if args.output else default_output
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    print(f"\nReport written to {output}")


if __name__ == "__main__":
    main()
