from __future__ import annotations

from typing import Any


def validate_schema(
    batch_schema: dict[str, str],
    contract: dict[str, Any],
) -> dict[str, Any]:
    """Validate an incoming column->type map against a contract dictionary."""
    contract_fields: dict[str, dict[str, Any]] = contract.get("fields", {})

    missing: list[str] = []
    type_mismatches: list[dict[str, str]] = []
    extra_fields: list[str] = []

    for field_name, spec in contract_fields.items():
        if spec.get("required") and field_name not in batch_schema:
            missing.append(field_name)

    for field_name, actual_type in batch_schema.items():
        spec = contract_fields.get(field_name)
        if spec is None:
            extra_fields.append(field_name)
            continue

        expected_type = spec.get("type")
        if expected_type and actual_type != expected_type:
            type_mismatches.append(
                {
                    "field": field_name,
                    "expected": str(expected_type),
                    "actual": str(actual_type),
                }
            )

    return {
        "missing": missing,
        "type_mismatches": type_mismatches,
        "extra_fields": extra_fields,
    }