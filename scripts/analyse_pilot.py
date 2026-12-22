#!/usr/bin/env python3
"""Aggregate Vericorvia pilot observations without mixing evidence grades."""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from collections import Counter, defaultdict
from pathlib import Path

CLASSIFICATIONS = {
    "preserved", "transported_only", "flattened", "truncated", "reinterpreted",
    "conditional", "unsupported", "unknown",
}
EVIDENCE_GRADES = {"A", "B", "C", "D"}
BOOLEAN = {"true", "false", "unknown"}
ANALYSIS_SETS = {"confirmatory", "exploratory"}
CASE_STATUSES = {"planned", "in_progress", "complete", "excluded"}
OUTCOMES = {"auto_resolved", "manually_resolved", "unresolved", "error_write_off", "false_match"}
# "Preserved" means the relationship remains usable, so each of these must be
# observed as true. A missing standard or export does not contradict it.
PRESERVED_REQUIRES = (
    "source_present", "actually_transported", "structure_preserved",
    "semantics_preserved", "endpoint_available", "operationally_usable",
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def number(value: str, field: str, row: int, errors: list[str]) -> float:
    try:
        result = float(value)
    except ValueError:
        errors.append(f"cost row {row}: {field} must be numeric")
        return 0.0
    if not math.isfinite(result) or result < 0:
        errors.append(f"cost row {row}: {field} must be finite and non-negative")
    return result


def nearest_rank(values: list[float], percentile: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return ordered[max(0, math.ceil(percentile * len(ordered)) - 1)]


def analyse(input_dir: Path) -> tuple[dict[str, object], list[str]]:
    errors: list[str] = []
    cases = read_csv(input_dir / "case_register.csv")
    boundaries = read_csv(input_dir / "boundary_observations.csv")
    costs = read_csv(input_dir / "cost_events.csv")

    case_by_id: dict[str, dict[str, str]] = {}
    for row_number, row in enumerate(cases, 2):
        case_id = row.get("study_case_id", "")
        if not case_id or case_id in case_by_id:
            errors.append(f"case row {row_number}: missing or duplicate study_case_id")
            continue
        case_by_id[case_id] = row
        if row.get("confirmatory_or_exploratory") not in ANALYSIS_SETS:
            errors.append(f"case row {row_number}: confirmatory_or_exploratory must be one of {sorted(ANALYSIS_SETS)}")
        status = row.get("status")
        if status not in CASE_STATUSES:
            errors.append(f"case row {row_number}: status must be one of {sorted(CASE_STATUSES)}")
        if status == "excluded" and not (row.get("exclusion_reason") or "").strip():
            errors.append(f"case row {row_number}: excluded case requires exclusion_reason")
        if not (row.get("expected_occurrences") or "").isdecimal():
            errors.append(f"case row {row_number}: expected_occurrences must be a non-negative integer")

    # Every row is validated, but only complete cases contribute to results.
    analysed = {case_id for case_id, row in case_by_id.items() if row.get("status") == "complete"}
    observed_occurrences: dict[str, set[str]] = defaultdict(set)
    boundary_count = 0
    boundary_keys: set[tuple[str, str, str]] = set()
    groups: dict[tuple[str, str, str], dict[str, object]] = defaultdict(
        lambda: {"case_ids": set(), "counts": Counter()}
    )
    for row_number, row in enumerate(boundaries, 2):
        case_id = row.get("study_case_id", "")
        classification = row.get("classification", "")
        grade = row.get("evidence_grade", "")
        if case_id not in case_by_id:
            errors.append(f"boundary row {row_number}: unknown study_case_id {case_id!r}")
            continue
        if classification not in CLASSIFICATIONS:
            errors.append(f"boundary row {row_number}: invalid classification {classification!r}")
        if grade not in EVIDENCE_GRADES:
            errors.append(f"boundary row {row_number}: invalid evidence_grade {grade!r}")
        for field in ("source_present", "standard_transport_defined", "actually_transported", "structure_preserved", "semantics_preserved", "endpoint_available", "retained_exportable", "operationally_usable"):
            if row.get(field) not in BOOLEAN:
                errors.append(f"boundary row {row_number}: {field} must be true, false or unknown")
        if classification == "preserved":
            contradicting = [field for field in PRESERVED_REQUIRES if row.get(field) != "true"]
            if contradicting:
                errors.append(f"boundary row {row_number}: preserved requires true for {', '.join(contradicting)}")
        if not row.get("occurrence_id"):
            errors.append(f"boundary row {row_number}: occurrence_id is required")
        key = (case_id, row.get("boundary_id", ""), row.get("occurrence_id", ""))
        if key in boundary_keys:
            errors.append(f"boundary row {row_number}: duplicate case/boundary/occurrence")
        boundary_keys.add(key)
        if case_id not in analysed:
            continue
        boundary_count += 1
        observed_occurrences[case_id].add(row.get("occurrence_id", ""))
        case = case_by_id[case_id]
        group = groups[(case.get("confirmatory_or_exploratory", ""), case.get("scenario_code", ""), grade)]
        group["case_ids"].add(case_id)  # type: ignore[union-attr]
        group["counts"][classification] += 1  # type: ignore[index]

    # An unrecorded occurrence would silently shrink the denominator; it must be
    # registered explicitly, for example as unknown or unsupported.
    for case_id in sorted(analysed):
        expected = case_by_id[case_id].get("expected_occurrences") or ""
        observed = len(observed_occurrences[case_id])
        if expected.isdecimal() and int(expected) != observed:
            errors.append(f"case {case_id}: expected {expected} occurrences but {observed} were observed")

    cost_count = 0
    unanalysed_false_matches = 0
    cost_groups: dict[tuple[str, str, str], dict[str, list[float] | int]] = defaultdict(
        lambda: {"active": [], "elapsed": [], "false_matches": 0}
    )
    event_ids: set[str] = set()
    for row_number, row in enumerate(costs, 2):
        case_id = row.get("study_case_id", "")
        grade = row.get("evidence_grade", "")
        event_id = row.get("event_id", "")
        if case_id not in case_by_id:
            errors.append(f"cost row {row_number}: unknown study_case_id {case_id!r}")
            continue
        if not event_id or event_id in event_ids:
            errors.append(f"cost row {row_number}: missing or duplicate event_id")
        event_ids.add(event_id)
        if grade not in EVIDENCE_GRADES:
            errors.append(f"cost row {row_number}: invalid evidence_grade {grade!r}")
        outcome = row.get("outcome")
        if outcome not in OUTCOMES:
            errors.append(f"cost row {row_number}: outcome must be one of {sorted(OUTCOMES)}, not {outcome!r}")
        active_minutes = number(row.get("active_minutes") or "", "active_minutes", row_number, errors)
        elapsed_hours = number(row.get("elapsed_hours") or "", "elapsed_hours", row_number, errors)
        if case_id not in analysed:
            # A false match is a stop event, so excluding its case must not hide it.
            unanalysed_false_matches += outcome == "false_match"
            continue
        cost_count += 1
        case = case_by_id[case_id]
        group = cost_groups[(case.get("confirmatory_or_exploratory", ""), case.get("scenario_code", ""), grade)]
        group["active"].append(active_minutes)  # type: ignore[union-attr]
        group["elapsed"].append(elapsed_hours)  # type: ignore[union-attr]
        if outcome == "false_match":
            group["false_matches"] = int(group["false_matches"]) + 1

    results: list[dict[str, object]] = []
    for key in sorted(set(groups) | set(cost_groups)):
        analysis_set, scenario, grade = key
        boundary_group = groups.get(key, {"case_ids": set(), "counts": Counter()})
        cost_group = cost_groups.get(key, {"active": [], "elapsed": [], "false_matches": 0})
        active = list(cost_group["active"])  # type: ignore[arg-type]
        elapsed = list(cost_group["elapsed"])  # type: ignore[arg-type]
        counts = boundary_group["counts"]
        result: dict[str, object] = {
            "analysis_set": analysis_set,
            "scenario_code": scenario,
            "evidence_grade": grade,
            "case_count": len(boundary_group["case_ids"]),
            "occurrence_count": sum(counts.values()),
            **{f"{name}_count": counts[name] for name in sorted(CLASSIFICATIONS)},
            "false_match_count": cost_group["false_matches"],
            "cost_event_count": len(active),
            "median_active_minutes": statistics.median(active) if active else None,
            "p90_active_minutes": nearest_rank(active, 0.90),
            "median_elapsed_hours": statistics.median(elapsed) if elapsed else None,
        }
        results.append(result)

    return {
        "analysis_version": "pilot-analysis-0.2",
        "case_count": len(analysed),
        "cases_not_analysed": {
            status: sum(row.get("status") == status for row in case_by_id.values())
            for status in sorted(CASE_STATUSES - {"complete"})
        },
        "false_matches_not_analysed": unanalysed_false_matches,
        "boundary_observation_count": boundary_count,
        "cost_event_count": cost_count,
        "groups": results,
        "limitations": [
            "Groups are separated by analysis set, scenario and evidence grade.",
            "Only cases with status complete are analysed; other cases are counted separately.",
            "Nearest-rank p90 is descriptive and should not be interpreted for small samples.",
            "The output does not infer H0-H3; apply the pre-registered rubric with normative evidence.",
        ],
    }, errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--expect", type=Path, help="Compare canonical JSON with an expected fixture")
    args = parser.parse_args()
    result, errors = analyse(args.input_dir)
    if errors:
        for error in errors:
            print(f"FAIL {error}")
        return 1
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    if args.expect:
        expected = json.loads(args.expect.read_text(encoding="utf-8"))
        if result != expected:
            print("FAIL analysis output differs from expected fixture")
            return 1
        print("PASS pilot analysis matches expected fixture")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
