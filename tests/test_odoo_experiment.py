"""Checks on the stored Odoo experiment that do not need Docker."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

EXPERIMENT = Path(__file__).resolve().parents[1] / "experiments" / "odoo-camt053"
sys.path.insert(0, str(EXPERIMENT))

import evaluate  # noqa: E402
import make_inputs  # noqa: E402


class OdooExperimentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = json.loads((EXPERIMENT / "scenarios.json").read_text(encoding="utf-8"))
        self.observed = json.loads((EXPERIMENT / "results" / "observations.json").read_text(encoding="utf-8"))

    def test_inputs_match_scenarios(self) -> None:
        for version in make_inputs.VERSIONS:
            for scenario in self.config["scenarios"]:
                path = EXPERIMENT / "inputs" / f"camt.053.001.{version}" / f"{scenario['id']}.xml"
                with self.subTest(path=path.name, version=version):
                    self.assertEqual(path.read_bytes(), make_inputs.build(scenario, self.config, version))

    def test_summary_matches_observations(self) -> None:
        stored = (EXPERIMENT / "results" / "summary.md").read_text(encoding="utf-8")
        self.assertEqual(stored, evaluate.render(self.config, self.observed))

    def test_every_combination_was_observed_once(self) -> None:
        runs = [(run["scenario"], run["message"], run["rules"]) for run in self.observed["observations"]]
        self.assertEqual(len(runs), len(set(runs)))
        self.assertEqual(len(runs), len(self.config["scenarios"]) * len(make_inputs.VERSIONS) * 2)

    def test_envelope_agrees_with_outcome(self) -> None:
        for row in evaluate.evaluate(self.config, self.observed):
            with self.subTest(**{key: row[key] for key in ("scenario", "message", "rules")}):
                self.assertEqual(row["envelope_valid"], row["automatic"] == "correct")

    def test_classification(self) -> None:
        cases = {
            ("structured", "own_field"): "preserved",
            ("structured", "text"): "flattened",
            ("structured", "absent"): "unsupported",
            ("text", "text"): "preserved",
            ("text", "absent"): "unsupported",
            ("not_sent", "absent"): "not_sent",
        }
        for arguments, expected in cases.items():
            with self.subTest(arguments=arguments):
                self.assertEqual(evaluate.classify(*arguments), expected)

    def test_outcome(self) -> None:
        expected = {"A": "100.00", "B": "50.00"}
        self.assertEqual(evaluate.outcome([], expected), "none")
        self.assertEqual(evaluate.outcome([{"invoice": "A", "amount": "100.00"}], expected), "wrong")
        split = [{"invoice": "A", "amount": "60.00"}, {"invoice": "A", "amount": "40.00"}, {"invoice": "B", "amount": "50.00"}]
        self.assertEqual(evaluate.outcome(split, expected), "correct")


if __name__ == "__main__":
    unittest.main()
