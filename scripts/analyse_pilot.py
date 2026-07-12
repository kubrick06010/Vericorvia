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


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def number(value: str, field: str, row: int, errors: list[str]) -> float:
    try:
        result = float(value)
    except ValueError:
        errors.append(f"row {row}: {field} must be numeric")
        return 0.0
    if not math.isfinite(result) or result < 0:
        errors.append(f"row {row}: {field} must be finite and non-negative")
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
        else:
            case_by_id[case_id] = row

    boundary_keys: set[tuple[str, str, str]] = set()
    groups: dict[tuple[str, str], dict[str, object]] = defaultdict(
        lambda: {"case_ids": set(), "counts": Counter(), "false_matches": 0}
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
        key = (case_id, row.get("boundary_id", ""), row.get("occurrence_id", ""))
        if key in boundary_keys:
            errors.append(f"boundary row {row_number}: duplicate case/boundary/occurrence")
        boundary_keys.add(key)
        scenario = case_by_id[case_id].get("scenario_code", "")
        group = groups[(scenario, grade)]
        group["case_ids"].add(case_id)  # type: ignore[union-attr]
        group["counts"][classification] += 1  # type: ignore[index]

    cost_groups: dict[tuple[str, str], dict[str, list[float] | int]] = defaultdict(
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
        scenario = case_by_id[case_id].get("scenario_code", "")
        group = cost_groups[(scenario, grade)]
        group["active"].append(number(row.get("active_minutes", ""), "active_minutes", row_number, errors))  # type: ignore[union-attr]
        group["elapsed"].append(number(row.get("elapsed_hours", ""), "elapsed_hours", row_number, errors))  # type: ignore[union-attr]
        if row.get("outcome") == "false_match":
            group["false_matches"] = int(group["false_matches"]) + 1

    results: list[dict[str, object]] = []
    for key in sorted(set(groups) | set(cost_groups)):
        scenario, grade = key
        boundary_group = groups.get(key, {"case_ids": set(), "counts": Counter()})
        cost_group = cost_groups.get(key, {"active": [], "elapsed": [], "false_matches": 0})
        active = list(cost_group["active"])  # type: ignore[arg-type]
        elapsed = list(cost_group["elapsed"])  # type: ignore[arg-type]
        counts = boundary_group["counts"]
        result: dict[str, object] = {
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
        "analysis_version": "pilot-analysis-0.1",
        "case_count": len(case_by_id),
        "boundary_observation_count": len(boundaries),
        "cost_event_count": len(costs),
        "groups": results,
        "limitations": [
            "Groups are separated by scenario and evidence grade.",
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
