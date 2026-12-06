import io
import json
import tempfile
import unittest
import urllib.error
import zipfile
from pathlib import Path
from unittest.mock import patch

import Executar_Piloto_SEC as runner


class SampleSelectionTests(unittest.TestCase):
    def test_selection_is_repeatable_and_does_not_mutate_frame(self):
        filings = [{"adsh": str(index)} for index in range(20)]
        original = filings.copy()

        first = runner.select_sample(filings, 5, 20261220)
        second = runner.select_sample(filings, 5, 20261220)

        self.assertEqual(first, second)
        self.assertEqual(len(first), 5)
        self.assertEqual(filings, original)


class ResumeRunTests(unittest.TestCase):
    def test_loads_a_valid_incomplete_run_and_checks_its_artifacts(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            run_dir = Path(temporary_directory)
            dataset_zip = run_dir / "sec_2026q1.zip"
            dataset_zip.write_bytes(b"dataset")
            filings = [
                {"adsh": "0000000001-26-000001", "cik": "1", "name": "One", "instance": "one.xml"},
                {"adsh": "0000000002-26-000002", "cik": "2", "name": "Two", "instance": "two.xml"},
            ]
            archive = run_dir / "001_0000000001_26_000001" / "one-xbrl.zip"
            log1 = run_dir / "efm_runs" / "one.run1.xml"
            log2 = run_dir / "efm_runs" / "one.run2.xml"
            for path in (archive, log1, log2):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"artifact")
            manifest = {
                "status": "running",
                "quarter": "2026q1",
                "seed": 7,
                "eligible_filings": 2,
                "sample_size": 2,
                "selected_filings": runner.selected_filing_metadata(filings),
                "dataset_sha256": runner.sha256(dataset_zip),
                "completed_filings": 1,
                "filings": [{
                    "index": 1,
                    "adsh": filings[0]["adsh"],
                    "archive": str(archive.relative_to(run_dir)),
                    "archive_sha256": runner.sha256(archive),
                    "log1": str(log1.relative_to(run_dir)),
                    "log2": str(log2.relative_to(run_dir)),
                }],
            }
            (run_dir / "manifest.json").write_text(
                json.dumps(manifest), encoding="utf-8"
            )

            with patch.multiple(
                runner,
                RUN_DIR=run_dir,
                DATASET_ZIP=dataset_zip,
                QUARTER="2026q1",
                SEED=7,
                SAMPLE_SIZE=2,
            ):
                resumed = runner.load_resume_manifest(filings, eligible_count=2)

            self.assertEqual(resumed["completed_filings"], 1)

    def test_rejects_a_resume_with_a_different_seed(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            run_dir = Path(temporary_directory)
            dataset_zip = run_dir / "sec_2026q1.zip"
            dataset_zip.write_bytes(b"dataset")
            manifest = {
                "status": "running",
                "quarter": "2026q1",
                "seed": 7,
                "eligible_filings": 0,
                "sample_size": 0,
                "selected_filings": [],
                "dataset_sha256": runner.sha256(dataset_zip),
                "completed_filings": 0,
                "filings": [],
            }
            (run_dir / "manifest.json").write_text(
                json.dumps(manifest), encoding="utf-8"
            )

            with patch.multiple(
                runner,
                RUN_DIR=run_dir,
                DATASET_ZIP=dataset_zip,
                QUARTER="2026q1",
                SEED=8,
                SAMPLE_SIZE=0,
            ):
                with self.assertRaisesRegex(RuntimeError, "field 'seed'"):
                    runner.load_resume_manifest([], eligible_count=0)


class NormalizationTests(unittest.TestCase):
    def test_set_valued_property_members_are_sorted(self):
        value = "{link:presentationLink, link:calculationLink, link:definitionLink}"
        self.assertEqual(
            runner.normalize_set_text(value),
            "{link:calculationLink, link:definitionLink, link:presentationLink}",
        )

    def test_concept_enumeration_is_sorted(self):
        text = "Abstract items: IncomeTaxesPaidNetAbstract, NoncashItemsAbstract, AdditionalCashAbstract."
        normalized = runner.normalize_enumeration_lists(text)
        self.assertEqual(
            normalized,
            "Abstract items: AdditionalCashAbstract, IncomeTaxesPaidNetAbstract, NoncashItemsAbstract.",
        )

    def test_prose_enumeration_is_left_unchanged(self):
        text = "Reported for assets, liabilities, equity and other items."
        self.assertEqual(runner.normalize_enumeration_lists(text), text)


class SecDownloadTests(unittest.TestCase):
    def test_downloads_only_the_accession_xbrl_zip(self):
        row = {"cik": "1234", "adsh": "0001234567-26-000001"}
        index = {
            "directory": {
                "item": [
                    {"name": "0001234567-26-000001.htm"},
                    {"name": "0001234567-26-000001-xbrl.zip"},
                ]
            }
        }
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, "w") as archive:
            archive.writestr("instance.xml", "<xbrl/>")

        with tempfile.TemporaryDirectory() as temporary_directory:
            with patch.object(
                runner,
                "sec_get",
                side_effect=[json.dumps(index).encode(), zip_buffer.getvalue()],
            ) as get:
                archive_path, source_url = runner.download_xbrl_archive(
                    row, Path(temporary_directory)
                )

            self.assertTrue(zipfile.is_zipfile(archive_path))
            self.assertEqual(archive_path.name, "0001234567-26-000001-xbrl.zip")
            self.assertTrue(source_url.endswith(archive_path.name))
            self.assertEqual(get.call_count, 2)

    def test_sec_request_requires_identifying_user_agent_before_network(self):
        with (
            patch.object(runner, "USER_AGENT", ""),
            patch.object(runner.urllib.request, "urlopen") as urlopen,
        ):
            with self.assertRaisesRegex(RuntimeError, "valid contact email"):
                runner.sec_get("https://www.sec.gov/example")

        urlopen.assert_not_called()

    def test_sec_request_rejects_malformed_contact_before_network(self):
        with (
            patch.object(runner, "USER_AGENT", "Researcher name@hotmailcom"),
            patch.object(runner.urllib.request, "urlopen") as urlopen,
        ):
            with self.assertRaisesRegex(RuntimeError, "name@domain.tld"):
                runner.sec_get("https://www.sec.gov/example")

        urlopen.assert_not_called()

    def test_sec_get_retries_transient_http_error(self):
        error = urllib.error.HTTPError(
            "https://www.sec.gov/example",
            429,
            "Too Many Requests",
            {"Retry-After": "1"},
            None,
        )
        with (
            patch.object(runner, "USER_AGENT", "Researcher researcher@example.org"),
            patch.object(
                runner.urllib.request,
                "urlopen",
                side_effect=[error, io.BytesIO(b"ok")],
            ) as urlopen,
            patch.object(runner.time, "sleep"),
        ):
            self.assertEqual(runner.sec_get("https://www.sec.gov/example"), b"ok")

        self.assertEqual(urlopen.call_count, 2)

    def test_sec_get_does_not_retry_forbidden_response(self):
        error = urllib.error.HTTPError(
            "https://www.sec.gov/example", 403, "Forbidden", {}, None
        )
        with (
            patch.object(runner, "USER_AGENT", "Researcher researcher@example.org"),
            patch.object(
                runner.urllib.request, "urlopen", side_effect=error
            ) as urlopen,
            patch.object(runner.time, "sleep"),
        ):
            with self.assertRaisesRegex(RuntimeError, "HTTP 403"):
                runner.sec_get("https://www.sec.gov/example")

        self.assertEqual(urlopen.call_count, 1)


if __name__ == "__main__":
    unittest.main()
