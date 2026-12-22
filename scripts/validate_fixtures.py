#!/usr/bin/env python3
"""Validate non-normative Vericorvia research fixtures using only Python stdlib."""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "examples" / "fixtures"
EXPECTED_VERSION = "research-fixture-0.1"
ALLOWED_RECORD_TYPES = {
    "invoice",
    "credit_note",
    "payment",
    "refund",
    "return",
    "sale",
    "sale_item",
}
ALLOWED_RELATIONSHIPS = {
    "settles",
    "partially_settles",
    "credits",
    "refunds",
    "returns",
    "part_of",
    "reverses_value_from",
    "supersedes",
}
VALUE_RELATIONSHIPS = {"settles", "partially_settles", "credits"}
SOURCE_CONSUMING_RELATIONSHIPS = VALUE_RELATIONSHIPS | {"part_of"}
OBLIGATIONS = {"invoice", "sale"}
# Allowed (source types, target types). "supersedes" links records of one type.
RELATIONSHIP_ENDPOINTS = {
    "settles": ({"payment"}, OBLIGATIONS),
    "partially_settles": ({"payment"}, OBLIGATIONS),
    "credits": ({"credit_note"}, OBLIGATIONS),
    "refunds": ({"refund"}, OBLIGATIONS | {"sale_item", "return", "credit_note", "payment"}),
    "returns": ({"return"}, {"sale", "sale_item"}),
    "part_of": ({"sale_item"}, {"sale"}),
    "reverses_value_from": ({"refund"}, {"payment"}),
}


def money(value: object, location: str, errors: list[str]) -> Decimal:
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError):
        errors.append(f"{location}: invalid decimal {value!r}")
        return Decimal("0")
    if not amount.is_finite():
        errors.append(f"{location}: amount must be finite")
        return Decimal("0")
    if amount < 0:
        errors.append(f"{location}: amount must not be negative")
    if amount.normalize().as_tuple().exponent < -2:
        errors.append(f"{location}: amount must have at most two decimal places")
    return amount


def validate(data: object, filename: str) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return [f"{filename}: root must be an object"]

    if data.get("fixture_version") != EXPECTED_VERSION:
        errors.append(f"{filename}: unsupported fixture_version")
    if not isinstance(data.get("scenario_id"), str) or not data["scenario_id"]:
        errors.append(f"{filename}: scenario_id is required")
    currency = data.get("currency")
    if not isinstance(currency, str) or len(currency) != 3 or not currency.isupper():
        errors.append(f"{filename}: currency must be a three-letter uppercase code")
    if not isinstance(data.get("expected_valid"), bool):
        errors.append(f"{filename}: expected_valid must be boolean")

    raw_records = data.get("records")
    if not isinstance(raw_records, list) or not raw_records:
        return errors + [f"{filename}: records must be a non-empty array"]

    records: dict[str, dict[str, object]] = {}
    amounts: dict[str, Decimal] = {}
    for index, record in enumerate(raw_records):
        where = f"{filename}:records[{index}]"
        if not isinstance(record, dict):
            errors.append(f"{where}: must be an object")
            continue
        record_id = record.get("id")
        if not isinstance(record_id, str) or not record_id:
            errors.append(f"{where}: id is required")
            continue
        if record_id in records:
            errors.append(f"{where}: duplicate id {record_id}")
            continue
        record_type = record.get("type")
        if record_type not in ALLOWED_RECORD_TYPES:
            errors.append(f"{where}: unknown record type {record_type!r}")
        records[record_id] = record
        amounts[record_id] = money(record.get("amount"), f"{where}.amount", errors)

    raw_relationships = data.get("relationships")
    if not isinstance(raw_relationships, list):
        return errors + [f"{filename}: relationships must be an array"]

    applied_to_obligation: dict[str, Decimal] = defaultdict(lambda: Decimal("0"))
    applied_to_target: dict[tuple[str, str], Decimal] = defaultdict(lambda: Decimal("0"))
    consumed_from_source: dict[str, Decimal] = defaultdict(lambda: Decimal("0"))
    seen_relationships: set[tuple[str, str, str]] = set()

    for index, relationship in enumerate(raw_relationships):
        where = f"{filename}:relationships[{index}]"
        if not isinstance(relationship, dict):
            errors.append(f"{where}: must be an object")
            continue
        source = relationship.get("source")
        target = relationship.get("target")
        rel_type = relationship.get("type")
        if not all(isinstance(value, str) for value in (source, target, rel_type)):
            errors.append(f"{where}: source, target and type must be strings")
            continue
        if source not in records:
            errors.append(f"{where}: unknown source {source!r}")
        if target not in records:
            errors.append(f"{where}: unknown target {target!r}")
        if rel_type not in ALLOWED_RELATIONSHIPS:
            errors.append(f"{where}: unknown relationship type {rel_type!r}")
        if source == target:
            errors.append(f"{where}: a record cannot be related to itself")
        if source in records and target in records:
            source_type = records[source].get("type")
            target_type = records[target].get("type")
            if rel_type in RELATIONSHIP_ENDPOINTS:
                sources, targets = RELATIONSHIP_ENDPOINTS[rel_type]
                if source_type not in sources or target_type not in targets:
                    errors.append(f"{where}: {rel_type} cannot link {source_type!r} to {target_type!r}")
            elif rel_type == "supersedes" and source_type != target_type:
                errors.append(f"{where}: supersedes must link records of the same type")
        key = (source, target, rel_type)
        if key in seen_relationships:
            errors.append(f"{where}: duplicate typed relationship {key}")
        seen_relationships.add(key)
        allocated = money(relationship.get("allocated_amount"), f"{where}.allocated_amount", errors)
        # Evidence links such as refunds/reverses_value_from may point to more
        # than one related record without allocating the source value twice.
        if source in records and rel_type in SOURCE_CONSUMING_RELATIONSHIPS:
            consumed_from_source[source] += allocated
        elif source in records and rel_type != "supersedes" and allocated > amounts[source]:
            errors.append(f"{where}: allocated amount {allocated} exceeds source amount ({amounts[source]})")
        if rel_type in VALUE_RELATIONSHIPS and target in records:
            applied_to_obligation[target] += allocated
        # A superseding record may legitimately differ in value from the original.
        if target in records and rel_type != "supersedes":
            group = "settlement and credit" if rel_type in VALUE_RELATIONSHIPS else rel_type
            applied_to_target[(target, group)] += allocated

    for source, consumed in consumed_from_source.items():
        if consumed > amounts[source]:
            errors.append(
                f"{filename}: allocations from {source} ({consumed}) exceed source amount ({amounts[source]})"
            )

    for (target, group), applied in applied_to_target.items():
        if applied > amounts[target]:
            errors.append(
                f"{filename}: {group} allocations to {target} ({applied}) exceed its amount ({amounts[target]})"
            )

    expected_open = data.get("expected_open_amounts")
    if not isinstance(expected_open, dict):
        errors.append(f"{filename}: expected_open_amounts must be an object")
    else:
        for target, raw_expected in expected_open.items():
            if target not in records:
                errors.append(f"{filename}: expected open amount has unknown target {target}")
                continue
            expected = money(raw_expected, f"{filename}:expected_open_amounts.{target}", errors)
            calculated = amounts[target] - applied_to_obligation[target]
            if calculated != expected:
                errors.append(
                    f"{filename}: open amount for {target} is {calculated}, expected {expected}"
                )

    return errors


def main() -> int:
    files = sorted(path for path in FIXTURES.glob("*.json"))
    if not files:
        print("No fixture JSON files found", file=sys.stderr)
        return 1

    unexpected = 0
    for path in files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"FAIL {path.name}: cannot read JSON: {exc}")
            unexpected += 1
            continue
        errors = validate(data, path.name)
        expected_valid = isinstance(data, dict) and data.get("expected_valid") is True
        actual_valid = not errors
        # A malformed root carries no expectation, so it can never count as a pass.
        expectation_met = isinstance(data, dict) and actual_valid == expected_valid
        label = "PASS" if expectation_met else "FAIL"
        result = "valid" if actual_valid else "invalid"
        print(f"{label} {path.name}: {result} as expected={expected_valid}")
        if errors:
            for error in errors:
                print(f"  - {error}")
        if not expectation_met:
            unexpected += 1

    print(f"Validated {len(files)} fixtures; unexpected results: {unexpected}")
    return 1 if unexpected else 0


if __name__ == "__main__":
    raise SystemExit(main())
