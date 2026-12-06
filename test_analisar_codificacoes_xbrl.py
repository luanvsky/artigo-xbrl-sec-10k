import tempfile
import unittest
from pathlib import Path

import Analisar_Codificacoes_XBRL as analysis


class KappaTests(unittest.TestCase):
    def test_perfect_agreement_gives_kappa_one(self):
        pairs = [("CALCULO", "CALCULO"), ("FORMULA", "FORMULA")]
        self.assertEqual(analysis.cohen_kappa(pairs)["kappa"], 1.0)

    def test_known_partial_agreement(self):
        pairs = [
            ("CALCULO", "CALCULO"),
            ("CALCULO", "FORMULA"),
            ("FORMULA", "FORMULA"),
            ("FORMULA", "CALCULO"),
        ]
        result = analysis.cohen_kappa(pairs)
        self.assertEqual(result["agreement"], 0.5)
        self.assertEqual(result["expected_agreement"], 0.5)
        self.assertEqual(result["kappa"], 0.0)

    def test_constant_coder_yields_chance_agreement(self):
        pairs = [("EXTENSAO", "EXTENSAO"), ("EXTENSAO", "CALCULO")]
        result = analysis.cohen_kappa(pairs)
        self.assertEqual(result["agreement"], 0.5)
        self.assertEqual(result["expected_agreement"], 0.5)
        self.assertEqual(result["kappa"], 0.0)

    def test_below_chance_agreement_is_negative(self):
        pairs = [
            ("EXTENSAO", "CALCULO"),
            ("EXTENSAO", "CALCULO"),
            ("CALCULO", "EXTENSAO"),
            ("CALCULO", "EXTENSAO"),
        ]
        result = analysis.cohen_kappa(pairs)
        self.assertEqual(result["agreement"], 0.0)
        self.assertEqual(result["expected_agreement"], 0.5)
        self.assertEqual(result["kappa"], -1.0)


class SheetTests(unittest.TestCase):
    def test_semicolon_sheets_are_parsed(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "sheet.csv"
            path.write_text(
                "occurrence_id;message_code;classification;rationale\n"
                "OBS-1;EFM.6.05.42;TAXONOMIA_CONCEITO;conceito depreciado\n",
                encoding="utf-8-sig",
            )
            mapping, duplicates, unknown = analysis.sheet_by_occurrence(path)
            delimiter = analysis.sniff_delimiter(path)

        self.assertEqual(delimiter, ";")
        self.assertEqual(mapping["OBS-1"]["classification"], "TAXONOMIA_CONCEITO")
        self.assertEqual(duplicates, [])
        self.assertEqual(unknown, [])

    def test_unknown_labels_are_reported(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "sheet.csv"
            path.write_text(
                "occurrence_id,classification,rationale\nOBS-1,invalida,x\n",
                encoding="utf-8",
            )
            _, _, unknown = analysis.sheet_by_occurrence(path)

        self.assertEqual(unknown, [{"occurrence_id": "OBS-1", "classification": "INVALIDA"}])


class CodeSheetTests(unittest.TestCase):
    def test_code_level_sheet_is_keyed_by_message_code(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "codes.csv"
            path.write_text(
                "message_code;occurrences;classification;rationale\n"
                "EFM.6.05.42;2646;TAXONOMIA_CONCEITO;conceito depreciado\n",
                encoding="utf-8-sig",
            )
            mapping, duplicates, unknown = analysis.code_sheet_mapping(path)

        self.assertEqual(mapping["EFM.6.05.42"]["classification"], "TAXONOMIA_CONCEITO")
        self.assertEqual(duplicates, [])
        self.assertEqual(unknown, [])

    def test_code_level_sheet_reports_invalid_label(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            path = Path(temporary_directory) / "codes.csv"
            path.write_text(
                "message_code,classification,rationale\nEFM.6.05.42,OUTRA,x\n",
                encoding="utf-8",
            )
            _, _, unknown = analysis.code_sheet_mapping(path)

        self.assertEqual(unknown, [{"message_code": "EFM.6.05.42", "classification": "OUTRA"}])


class CodeAgreementTests(unittest.TestCase):
    def write_sheets(self, directory, answers_a, answers_b):
        header = "message_code,occurrences,classification,rationale\n"
        paths = []
        for name, answers in (("A", answers_a), ("B", answers_b)):
            rows = "".join(
                f"{code},1,{label},{rationale}\n"
                for code, (label, rationale) in answers.items()
            )
            path = directory / f"codes_{name}.csv"
            path.write_text(header + rows, encoding="utf-8")
            paths.append(path)
        return paths

    def test_reports_kappa_and_disagreements(self):
        answers_a = {
            "C1": ("CALCULO", "soma diverge"),
            "C2": ("REGRA_SEMANTICA", "valor negativo"),
            "C3": ("DIMENSIONAL", "membro invalido"),
        }
        answers_b = {
            "C1": ("CALCULO", "total nao bate"),
            "C2": ("CALCULO", "componentes divergem"),
            "C3": ("DIMENSIONAL", "eixo inadequado"),
        }
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            path_a, path_b = self.write_sheets(directory, answers_a, answers_b)
            report = analysis.code_agreement(path_a, path_b)

        self.assertEqual(report["matched_codes"], 3)
        self.assertEqual(report["agreed_codes"], 2)
        self.assertEqual(report["disagreement_count"], 1)
        self.assertEqual(report["disagreements"][0]["message_code"], "C2")
        self.assertTrue(report["independent_coding_plausible"])

    def test_flags_copied_rationales(self):
        answers = {"C1": ("CALCULO", "soma diverge"), "C2": ("DIMENSIONAL", "membro invalido")}
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            path_a, path_b = self.write_sheets(directory, answers, dict(answers))
            report = analysis.code_agreement(path_a, path_b)

        self.assertEqual(report["kappa"], 1.0)
        self.assertFalse(report["independent_coding_plausible"])


class PilotReportTests(unittest.TestCase):
    def write_pair(self, directory, first_answers, second_answers):
        header = "occurrence_id,message_code,classification,rationale\n"
        for name, answers in (("A", first_answers), ("B", second_answers)):
            rows = "".join(
                f"{occurrence_id},EFM.6.05.42,{label},{rationale}\n"
                for occurrence_id, (label, rationale) in answers.items()
            )
            (directory / f"coder_{name}.csv").write_text(
                header + rows, encoding="utf-8"
            )
        return directory / "coder_A.csv", directory / "coder_B.csv"

    def test_flags_reused_answers_as_not_independent(self):
        answers = {"OBS-1": ("CALCULO", "soma diverge"), "OBS-2": ("FORMULA", "assertiva falhou")}
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            path_a, path_b = self.write_pair(directory, answers, dict(answers))
            report = analysis.pilot_report(path_a, path_b)

        self.assertEqual(report["kappa"], 1.0)
        self.assertFalse(report["independent_coding_plausible"])

    def test_accepts_independent_answers(self):
        first = {"OBS-1": ("CALCULO", "soma diverge"), "OBS-2": ("FORMULA", "assertiva falhou")}
        second = {"OBS-1": ("CALCULO", "total não bate"), "OBS-2": ("FORMULA", "regra quebrada")}
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            path_a, path_b = self.write_pair(directory, first, second)
            report = analysis.pilot_report(path_a, path_b)

        self.assertTrue(report["independent_coding_plausible"])


if __name__ == "__main__":
    unittest.main()
