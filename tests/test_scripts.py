"""Regression tests for the research scripts, using only Python stdlib."""

from __future__ import annotations

import contextlib
import copy
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import analyse_pilot  # noqa: E402
import validate_fixtures  # noqa: E402
import validate_pilot_templates  # noqa: E402


class FixtureValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        path = ROOT / "examples" / "fixtures" / "simple_settlement.json"
        self.data = json.loads(path.read_text(encoding="utf-8"))

    def link(self, source: object, target: object, rel_type: str, amount: str) -> None:
        self.data["relationships"].append(
            {"source": source, "target": target, "type": rel_type, "allocated_amount": amount}
        )

    def assert_error(self, text: str) -> None:
        errors = validate_fixtures.validate(self.data, "test")
        self.assertTrue(any(text in error for error in errors), errors)

    def test_baseline_is_valid(self) -> None:
        self.assertEqual(validate_fixtures.validate(self.data, "test"), [])

    def test_non_finite_amounts_are_reported(self) -> None:
        for value in ("NaN", "sNaN", "Infinity", "-Infinity"):
            with self.subTest(value=value):
                self.data["records"][0]["amount"] = value
                self.assert_error("must be finite")

    def test_decimal_places(self) -> None:
        self.data["records"][0]["amount"] = "125.001"
        self.assert_error("at most two decimal places")
        self.data["records"][0]["amount"] = "125.000"
        self.assertEqual(validate_fixtures.validate(self.data, "test"), [])

    def test_overpayment_is_reported_without_declared_open_amount(self) -> None:
        self.data["records"].append({"id": "PAY-2", "type": "payment", "amount": "500.00"})
        self.link("PAY-2", "INV-S-001", "settles", "500.00")
        self.data["expected_open_amounts"] = {}
        self.assert_error("exceed its amount")

    def test_reversed_settlement_is_reported(self) -> None:
        self.data["relationships"] = []
        self.link("INV-S-001", "PAY-S-001", "settles", "125.00")
        self.assert_error("settles cannot link 'invoice' to 'payment'")

    def test_self_reference_is_reported(self) -> None:
        self.link("INV-S-001", "INV-S-001", "supersedes", "125.00")
        self.assert_error("cannot be related to itself")

    def test_refund_link_cannot_exceed_refund(self) -> None:
        self.data["records"].append({"id": "REF-1", "type": "refund", "amount": "10.00"})
        self.link("REF-1", "PAY-S-001", "reverses_value_from", "20.00")
        self.assert_error("exceeds source amount")

    def test_correction_may_exceed_original(self) -> None:
        self.data["records"].append({"id": "INV-2", "type": "invoice", "amount": "150.00"})
        self.link("INV-2", "INV-S-001", "supersedes", "150.00")
        self.assertEqual(validate_fixtures.validate(self.data, "test"), [])

    def test_non_string_endpoint_is_reported(self) -> None:
        self.link(["PAY-S-001"], "INV-S-001", "settles", "1.00")
        self.assert_error("must be strings")

    def test_non_object_root_fails_without_crashing(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "bad.json").write_text("[]", encoding="utf-8")
            with mock.patch.object(validate_fixtures, "FIXTURES", Path(folder)):
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    self.assertEqual(validate_fixtures.main(), 1)
        self.assertIn("root must be an object", output.getvalue())


class PilotAnalysisTests(unittest.TestCase):
    FILES = ("case_register", "boundary_observations", "cost_events")

    def setUp(self) -> None:
        folder = ROOT / "examples" / "pilot_analysis"
        self.tables = {name: analyse_pilot.read_csv(folder / f"{name}.csv") for name in self.FILES}

    def analyse(self) -> tuple[dict, list[str]]:
        with tempfile.TemporaryDirectory() as folder:
            for name, rows in self.tables.items():
                with Path(folder, f"{name}.csv").open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
                    writer.writeheader()
                    writer.writerows(rows)
            return analyse_pilot.analyse(Path(folder))

    def assert_error(self, text: str) -> None:
        _, errors = self.analyse()
        self.assertTrue(any(text in error for error in errors), errors)

    def test_expected_output(self) -> None:
        path = ROOT / "examples" / "pilot_analysis" / "expected.json"
        result, errors = self.analyse()
        self.assertEqual(errors, [])
        self.assertEqual(result, json.loads(path.read_text(encoding="utf-8")))

    def test_excluded_case_does_not_contribute(self) -> None:
        self.tables["case_register"][1].update(status="excluded", exclusion_reason="material_deviation")
        result, errors = self.analyse()
        self.assertEqual(errors, [])
        self.assertEqual(result["case_count"], 2)
        self.assertEqual(result["boundary_observation_count"], 3)
        self.assertEqual(result["cost_event_count"], 3)
        self.assertEqual(result["cases_not_analysed"]["excluded"], 1)
        self.assertNotIn("B", {group["evidence_grade"] for group in result["groups"]})

    def test_excluding_a_case_does_not_hide_its_false_match(self) -> None:
        self.tables["case_register"][1].update(status="excluded", exclusion_reason="stop_event")
        self.tables["cost_events"][1]["outcome"] = "false_match"
        result, errors = self.analyse()
        self.assertEqual(errors, [])
        self.assertEqual(result["false_matches_not_analysed"], 1)

    def test_exclusion_requires_reason(self) -> None:
        self.tables["case_register"][1]["status"] = "excluded"
        self.assert_error("requires exclusion_reason")

    def test_unknown_status_is_reported(self) -> None:
        self.tables["case_register"][1]["status"] = "exclude"
        self.assert_error("status must be one of")

    def test_exploratory_case_is_grouped_separately(self) -> None:
        # Same scenario and grade as CASE-SYN-001, so only the set separates them.
        self.tables["case_register"][1]["confirmatory_or_exploratory"] = "exploratory"
        for name in ("boundary_observations", "cost_events"):
            self.tables[name][1]["evidence_grade"] = "A"
        result, errors = self.analyse()
        self.assertEqual(errors, [])
        sets = [g["analysis_set"] for g in result["groups"] if g["scenario_code"] == "DC-01"]
        self.assertEqual(sets, ["confirmatory", "exploratory"])

    def test_missing_occurrence_is_reported(self) -> None:
        self.tables["case_register"][2]["expected_occurrences"] = "3"
        self.assert_error("expected 3 occurrences but 2 were observed")

    def test_same_occurrence_at_two_boundaries_counts_once(self) -> None:
        row = copy.deepcopy(self.tables["boundary_observations"][0])
        row["boundary_id"] = "ERP-EXPORT"
        self.tables["boundary_observations"].append(row)
        _, errors = self.analyse()
        self.assertEqual(errors, [])

    def test_preserved_must_match_observations(self) -> None:
        for value in ("false", "unknown"):
            with self.subTest(value=value):
                self.tables["boundary_observations"][0]["operationally_usable"] = value
                self.assert_error("preserved requires true for operationally_usable")

    def test_misspelled_false_match_is_reported(self) -> None:
        self.tables["cost_events"][0]["outcome"] = "false-match"
        self.assert_error("outcome must be one of")

    def test_false_match_is_counted(self) -> None:
        self.tables["cost_events"][0]["outcome"] = "false_match"
        result, errors = self.analyse()
        self.assertEqual(errors, [])
        self.assertEqual(sum(group["false_match_count"] for group in result["groups"]), 1)


class TemplateTests(unittest.TestCase):
    def test_aggregate_template_covers_every_classification(self) -> None:
        required = validate_pilot_templates.REQUIRED["aggregate_results.csv"]
        self.assertLessEqual({f"{name}_count" for name in analyse_pilot.CLASSIFICATIONS}, required)

    def test_public_templates_are_valid(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(validate_pilot_templates.main(), 0)


if __name__ == "__main__":
    unittest.main()
