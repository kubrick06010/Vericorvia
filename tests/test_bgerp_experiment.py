"""Checks on the stored bgERP experiment that do not need Docker."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

EXPERIMENT = Path(__file__).resolve().parents[1] / "experiments" / "bgerp-camt053"
sys.path.insert(0, str(EXPERIMENT))

import summarise_import  # noqa: E402


class BgerpExperimentTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = json.loads((summarise_import.SHARED / "scenarios.json").read_text(encoding="utf-8"))
        self.observed = json.loads((EXPERIMENT / "results" / "observations.json").read_text(encoding="utf-8"))

    def test_summary_matches_observations(self) -> None:
        stored = (EXPERIMENT / "results" / "summary.md").read_text(encoding="utf-8")
        self.assertEqual(stored, summarise_import.render(self.config, self.observed))

    def test_every_combination_was_observed_once(self) -> None:
        runs = [(run["scenario"], run["message"]) for run in self.observed["observations"]]
        self.assertEqual(len(runs), len(set(runs)))
        self.assertEqual(len(runs), len(self.config["scenarios"]) * 2)

    def test_stated_and_unstated_split_are_indistinguishable(self) -> None:
        rows = {(run["scenario"], run["message"]): run["rows"] for run in self.observed["observations"]}
        for message in {run["message"] for run in self.observed["observations"]}:
            with self.subTest(message=message):
                self.assertEqual(rows["partial-referred-document", message], rows["partial-unstructured", message])

    def test_unexpected_messages_are_rejected(self) -> None:
        self.observed["observations"][0]["warnings"] = ["skipped"]
        with self.assertRaises(ValueError):
            summarise_import.evaluate(self.config, self.observed)


if __name__ == "__main__":
    unittest.main()
