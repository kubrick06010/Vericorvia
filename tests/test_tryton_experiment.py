"""Checks on the stored Tryton experiment that do not need Docker."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

EXPERIMENT = Path(__file__).resolve().parents[1] / "experiments" / "tryton-camt053"
sys.path.insert(0, str(EXPERIMENT))

import summarise  # noqa: E402


class TrytonExperimentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = json.loads((summarise.SHARED / "scenarios.json").read_text(encoding="utf-8"))
        self.observed = json.loads((EXPERIMENT / "results" / "observations.json").read_text(encoding="utf-8"))

    def test_summary_matches_observations(self) -> None:
        stored = (EXPERIMENT / "results" / "summary.md").read_text(encoding="utf-8")
        self.assertEqual(stored, summarise.render(self.config, self.observed))

    def test_every_combination_was_observed_once(self) -> None:
        runs = [(run["scenario"], run["message"], run["rules"]) for run in self.observed["observations"]]
        self.assertEqual(len(runs), len(set(runs)))
        self.assertEqual(len(runs), len(self.config["scenarios"]) * 2 * len(summarise.RULES))

    def test_open_amounts_agree_with_result(self) -> None:
        for row in summarise.evaluate(self.config, self.observed):
            with self.subTest(**{key: row[key] for key in ("scenario", "message", "rules")}):
                self.assertEqual(row["open_amounts_correct"], row["result"] == "correct")

    def test_result(self) -> None:
        expected = {"A": "100.00"}
        right, wrong = {"invoice": "A", "amount": "100.00"}, {"invoice": "A", "amount": "400.00"}
        cases = [
            ([], False, "nothing drafted"),
            ([{"invoice": None, "amount": "0.00"}], True, "nothing drafted"),
            ([right], True, "correct"),
            ([wrong], True, "wrong"),
            ([wrong], False, "wrong, posting refused"),
        ]
        for drafted, posted, expected_result in cases:
            with self.subTest(drafted=drafted, posted=posted):
                self.assertEqual(summarise.result({"drafted": drafted, "posted": posted}, expected), expected_result)


if __name__ == "__main__":
    unittest.main()
