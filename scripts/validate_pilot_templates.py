#!/usr/bin/env python3
"""Validate the public blank instruments in the Vericorvia pilot kit."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "pilot" / "templates"

REQUIRED = {
    "system_inventory.csv": {"participant_id", "system_id", "role", "product_family", "product_version", "configuration_id", "jurisdiction", "standards_profile", "message_version", "evidence_custodian", "approval_reference"},
    "case_register.csv": {"study_case_id", "scenario_code", "confirmatory_or_exploratory", "jurisdiction", "organisation_band", "status"},
    "boundary_observations.csv": {"study_case_id", "boundary_id", "sequence", "relationship_type", "occurrence_id", "classification", "evidence_grade", "local_evidence_reference", "timestamp_utc"},
    "cost_events.csv": {"study_case_id", "event_id", "case_type", "manual_touches", "active_minutes", "elapsed_hours", "outcome", "evidence_grade"},
    "incidents_deviations.csv": {"record_id", "record_type", "study_case_id", "detected_at_utc", "severity", "protocol_version", "stop_triggered", "resolution"},
    "aggregate_results.csv": {"cohort", "scenario_code", "implementation_family_count", "case_count", "occurrence_count", "preserved_count", "transported_only_count", "flattened_count", "truncated_count", "reinterpreted_count", "conditional_count", "unsupported_count", "unknown_count", "false_match_count", "evidence_grade", "small_cell_suppressed"},
}

PROHIBITED = {"name", "email", "phone", "address", "account_number", "iban", "bic", "invoice_number", "payment_reference", "free_text", "raw_payload"}


def main() -> int:
    errors: list[str] = []
    actual_files = {path.name for path in TEMPLATES.glob("*.csv")}
    if missing_files := set(REQUIRED) - actual_files:
        errors.append(f"missing templates: {sorted(missing_files)}")
    if extra_files := actual_files - set(REQUIRED):
        errors.append(f"unregistered templates: {sorted(extra_files)}")

    for filename, required_fields in REQUIRED.items():
        path = TEMPLATES / filename
        if not path.exists():
            continue
        with path.open(newline="", encoding="utf-8") as handle:
            rows = [row for row in csv.reader(handle) if any(cell.strip() for cell in row)]
        if len(rows) != 1:
            errors.append(f"{filename}: public template must contain exactly one header row")
            continue
        header = rows[0]
        header_set = set(header)
        if len(header) != len(header_set):
            errors.append(f"{filename}: duplicate columns")
        if missing := required_fields - header_set:
            errors.append(f"{filename}: missing required fields {sorted(missing)}")
        if prohibited := PROHIBITED & header_set:
            errors.append(f"{filename}: prohibited direct-data fields {sorted(prohibited)}")
        if any(not value or value.strip() != value or value.lower() != value for value in header):
            errors.append(f"{filename}: headers must be non-empty lowercase snake_case")

    if errors:
        for error in errors:
            print(f"FAIL {error}")
        return 1
    print(f"PASS {len(REQUIRED)} blank pilot templates validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
