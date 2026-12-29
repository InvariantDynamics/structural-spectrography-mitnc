#!/usr/bin/env python3
"""Validate Structural Spectrography schema examples and structural invariants.

Uses ``jsonschema.Draft202012Validator`` (with RFC 3339 date-time format checking
and local schema registry resolution) when ``jsonschema`` is installed, and falls
back to an explicit strict Draft 2020-12 validator when running in a stdlib-only
Python environment. In both modes, enforces cross-field structural consistency
checks that JSON Schema alone cannot express (e.g., ``len(values) == len(names)
== len(mask)`` and ``len(frame.power) == len(frequencies)``).
"""

from __future__ import annotations

import argparse
from datetime import datetime
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

try:
    import jsonschema
    from jsonschema import Draft202012Validator, FormatChecker
    from referencing import Registry, Resource
except ImportError:  # pragma: no cover - stdlib fallback path
    jsonschema = None
    Draft202012Validator = None
    FormatChecker = None
    Registry = None
    Resource = None


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schemas"
EXAMPLE_DIR = SCHEMA_DIR / "examples"

RFC3339_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}[Tt ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[Zz]|[+-]\d{2}:\d{2})$"
)

EXAMPLES = {
    "field-series.v0.1.example.json": "field-series.v0.1.schema.json",
    "spectrogram.v0.1.example.json": "spectrogram.v0.1.schema.json",
    "spectral-features.v0.1.example.json": "spectral-features.v0.1.schema.json",
    "control-report.v0.1.example.json": "control-report.v0.1.schema.json",
    "corpus-artifact.v0.1.example.json": "corpus-artifact.v0.1.schema.json",
}

INVALID_EXAMPLES = {
    "invalid/field-series.missing-samples.invalid.json": (
        "field-series.v0.1.schema.json",
        "samples",
    ),
    "invalid/field-series.missing-mask.invalid.json": (
        "field-series.v0.1.schema.json",
        "mask",
    ),
    "invalid/field-series.extra-property.invalid.json": (
        "field-series.v0.1.schema.json",
        "undeclared_extra_field",
    ),
    "invalid/field-series.array-length-mismatch.invalid.json": (
        "field-series.v0.1.schema.json",
        "mask length",
    ),
    "invalid/field-series.bad-timestamp.invalid.json": (
        "field-series.v0.1.schema.json",
        "date-time",
    ),
    "invalid/spectrogram.negative-frequency.invalid.json": (
        "spectrogram.v0.1.schema.json",
        "frequencies",
    ),
    "invalid/spectrogram.power-length-mismatch.invalid.json": (
        "spectrogram.v0.1.schema.json",
        "power length",
    ),
    "invalid/spectrogram.extra-property.invalid.json": (
        "spectrogram.v0.1.schema.json",
        "unexpected_key",
    ),
    "invalid/spectral-features.zero-frame-count.invalid.json": (
        "spectral-features.v0.1.schema.json",
        "frame_count",
    ),
    "invalid/control-report.empty-controls.invalid.json": (
        "control-report.v0.1.schema.json",
        "controls",
    ),
    "invalid/corpus-artifact.bad-output-hash.invalid.json": (
        "corpus-artifact.v0.1.schema.json",
        "output_hash",
    ),
}


class ValidationError(Exception):
    pass


def _reject_nonstandard_json(constant: str) -> None:
    raise ValidationError(f"non-standard JSON numeric constant is forbidden: {constant}")


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f, parse_constant=_reject_nonstandard_json)


def is_valid_rfc3339_datetime(value: str) -> bool:
    if not isinstance(value, str) or RFC3339_RE.match(value) is None:
        return False
    normalized = value[:-1] + "+00:00" if value.endswith(("Z", "z")) else value
    try:
        datetime.fromisoformat(normalized)
    except ValueError:
        return False
    return True


def type_name(value: Any) -> str:
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    if value is None:
        return "null"
    return type(value).__name__


def schema_type_matches(expected: str | list[str], value: Any) -> bool:
    if isinstance(expected, list):
        return any(schema_type_matches(item, value) for item in expected)
    actual = type_name(value)
    if expected == "number":
        return actual in {"integer", "number"} and math.isfinite(value)
    if expected == "integer":
        return actual == "integer"
    return actual == expected


def resolve_ref(
    ref: str, schema: dict[str, Any], schemas: dict[str, dict[str, Any]]
) -> tuple[dict[str, Any], dict[str, Any]]:
    if ref.startswith("#/$defs/"):
        name = ref.removeprefix("#/$defs/")
        try:
            return schema["$defs"][name], schema
        except KeyError as exc:
            raise ValidationError(f"unresolved local ref {ref}") from exc

    if ref.endswith(".schema.json"):
        try:
            target = schemas[ref]
            return target, target
        except KeyError as exc:
            raise ValidationError(f"unresolved schema ref {ref}") from exc

    raise ValidationError(f"unsupported ref {ref}")


def validate_strict_fallback(
    value: Any,
    schema: dict[str, Any],
    schemas: dict[str, dict[str, Any]],
    path: str = "$",
    root_schema: dict[str, Any] | None = None,
) -> None:
    root_schema = root_schema or schema

    if "$ref" in schema:
        target, target_root = resolve_ref(schema["$ref"], root_schema, schemas)
        validate_strict_fallback(value, target, schemas, path, target_root)
        return

    if "const" in schema and value != schema["const"]:
        raise ValidationError(f"{path}: expected const {schema['const']!r}, got {value!r}")

    if "enum" in schema and not any(
        value == item and type(value) is type(item) for item in schema["enum"]
    ):
        raise ValidationError(f"{path}: value {value!r} not in enum {schema['enum']!r}")

    expected_type = schema.get("type")
    if expected_type is not None and not schema_type_matches(expected_type, value):
        raise ValidationError(f"{path}: expected {expected_type}, got {type_name(value)}")

    if isinstance(value, dict):
        for required_key in schema.get("required", []):
            if required_key not in value:
                raise ValidationError(f"{path}: missing required property {required_key!r}")

        properties = schema.get("properties", {})
        additional = schema.get("additionalProperties", True)
        for key, item_val in value.items():
            if key in properties:
                validate_strict_fallback(
                    item_val, properties[key], schemas, f"{path}.{key}", root_schema
                )
            elif additional is False:
                raise ValidationError(f"{path}: additional property {key!r} is not allowed")
            elif isinstance(additional, dict):
                validate_strict_fallback(
                    item_val, additional, schemas, f"{path}.{key}", root_schema
                )

    if isinstance(value, list):
        min_items = schema.get("minItems")
        if min_items is not None and len(value) < min_items:
            raise ValidationError(
                f"{path}: expected at least {min_items} items, got {len(value)}"
            )
        max_items = schema.get("maxItems")
        if max_items is not None and len(value) > max_items:
            raise ValidationError(
                f"{path}: expected at most {max_items} items, got {len(value)}"
            )
        if schema.get("uniqueItems"):
            encoded = [json.dumps(item, sort_keys=True) for item in value]
            if len(encoded) != len(set(encoded)):
                raise ValidationError(f"{path}: array items must be unique")

        item_schema = schema.get("items")
        if item_schema is not None:
            for index, item in enumerate(value):
                validate_strict_fallback(item, item_schema, schemas, f"{path}[{index}]", root_schema)

    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if not math.isfinite(value):
            raise ValidationError(f"{path}: numeric value must be finite")
        minimum = schema.get("minimum")
        if minimum is not None and value < minimum:
            raise ValidationError(f"{path}: expected >= {minimum}, got {value}")
        maximum = schema.get("maximum")
        if maximum is not None and value > maximum:
            raise ValidationError(f"{path}: expected <= {maximum}, got {value}")
        exclusive_min = schema.get("exclusiveMinimum")
        if exclusive_min is not None and value <= exclusive_min:
            raise ValidationError(f"{path}: expected > {exclusive_min}, got {value}")
        exclusive_max = schema.get("exclusiveMaximum")
        if exclusive_max is not None and value >= exclusive_max:
            raise ValidationError(f"{path}: expected < {exclusive_max}, got {value}")

    if isinstance(value, str):
        min_length = schema.get("minLength")
        if min_length is not None and len(value) < min_length:
            raise ValidationError(f"{path}: expected length >= {min_length}, got {len(value)}")
        max_length = schema.get("maxLength")
        if max_length is not None and len(value) > max_length:
            raise ValidationError(f"{path}: expected length <= {max_length}, got {len(value)}")
        pattern = schema.get("pattern")
        if pattern is not None and re.fullmatch(pattern, value) is None:
            raise ValidationError(f"{path}: value does not match pattern {pattern!r}")
        fmt = schema.get("format")
        if fmt == "date-time" and not is_valid_rfc3339_datetime(value):
            raise ValidationError(f"{path}: value {value!r} is not a valid RFC 3339 date-time")


def _build_jsonschema_registry(schemas: dict[str, dict[str, Any]]) -> Any:
    assert Registry is not None and Resource is not None
    registry = Registry()
    for name, schema in schemas.items():
        resource = Resource.from_contents(schema)
        schema_id = schema.get("$id")
        if isinstance(schema_id, str):
            registry = registry.with_resource(schema_id, resource)
        registry = registry.with_resource(name, resource)
    return registry


def _format_jsonschema_path(error: Any) -> str:
    parts = ["$"]
    for segment in error.absolute_path:
        if isinstance(segment, int):
            parts.append(f"[{segment}]")
        else:
            parts.append(f".{segment}")
    return "".join(parts)


def validate_with_jsonschema(
    value: Any, schema_name: str, schemas: dict[str, dict[str, Any]], registry: Any
) -> None:
    assert Draft202012Validator is not None and FormatChecker is not None
    checker = FormatChecker()

    @checker.checks("date-time")
    def _check_datetime(instance: object) -> bool:
        if not isinstance(instance, str):
            return True
        return is_valid_rfc3339_datetime(instance)

    validator = Draft202012Validator(
        schemas[schema_name], registry=registry, format_checker=checker
    )
    errors = sorted(validator.iter_errors(value), key=lambda err: list(err.absolute_path))
    if errors:
        first = errors[0]
        path = _format_jsonschema_path(first)
        raise ValidationError(f"{path}: {first.message}")


def validate_field_series_consistency(value: dict[str, Any], path: str = "$") -> None:
    names = value["schema"]["names"]
    expected_len = len(names)
    units = value["schema"].get("units")
    if units is not None and len(units) != expected_len:
        raise ValidationError(
            f"{path}.schema.units: units length ({len(units)}) != schema.names length ({expected_len})"
        )
    for idx, sample in enumerate(value["samples"]):
        values = sample["values"]
        mask = sample["mask"]
        if len(values) != expected_len:
            raise ValidationError(
                f"{path}.samples[{idx}].values: values length ({len(values)}) != "
                f"schema.names length ({expected_len})"
            )
        if len(mask) != expected_len:
            raise ValidationError(
                f"{path}.samples[{idx}].mask: mask length ({len(mask)}) != "
                f"schema.names length ({expected_len})"
            )


def validate_spectrogram_consistency(value: dict[str, Any], path: str = "$") -> None:
    frequencies = value["frequencies"]
    expected_bins = len(frequencies)
    for idx in range(1, expected_bins):
        if frequencies[idx] < frequencies[idx - 1]:
            raise ValidationError(
                f"{path}.frequencies[{idx}]: frequencies must be monotonically non-decreasing"
            )
    for idx, frame in enumerate(value["frames"]):
        power = frame["power"]
        if len(power) != expected_bins:
            raise ValidationError(
                f"{path}.frames[{idx}].power: power length ({len(power)}) != "
                f"frequencies length ({expected_bins})"
            )


def validate_corpus_consistency(value: dict[str, Any], path: str = "$") -> None:
    validate_field_series_consistency(value["sequence"], f"{path}.sequence")
    validate_spectrogram_consistency(value["spectrogram"], f"{path}.spectrogram")
    feature_name = value["feature_name"]
    if feature_name not in value["sequence"]["schema"]["names"]:
        raise ValidationError(
            f"{path}.feature_name: {feature_name!r} not present in sequence.schema.names"
        )
    if value["spectrogram"]["feature_name"] != feature_name:
        raise ValidationError(
            f"{path}.spectrogram.feature_name: does not match corpus feature_name {feature_name!r}"
        )
    if value["features"]["feature_name"] != feature_name:
        raise ValidationError(
            f"{path}.features.feature_name: does not match corpus feature_name {feature_name!r}"
        )
    if value["features"]["frame_count"] != len(value["spectrogram"]["frames"]):
        raise ValidationError(
            f"{path}.features.frame_count: does not match len(spectrogram.frames)"
        )
    if value["features"]["bin_count"] != len(value["spectrogram"]["frequencies"]):
        raise ValidationError(
            f"{path}.features.bin_count: does not match len(spectrogram.frequencies)"
        )


def validate_document(
    value: Any,
    schema_name: str,
    schemas: dict[str, dict[str, Any]],
    *,
    registry: Any = None,
    use_jsonschema: bool = True,
) -> None:
    if use_jsonschema and Draft202012Validator is not None:
        validate_with_jsonschema(value, schema_name, schemas, registry)
    else:
        validate_strict_fallback(value, schemas[schema_name], schemas)

    if schema_name == "field-series.v0.1.schema.json":
        validate_field_series_consistency(value)
    elif schema_name == "spectrogram.v0.1.schema.json":
        validate_spectrogram_consistency(value)
    elif schema_name == "corpus-artifact.v0.1.schema.json":
        validate_corpus_consistency(value)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate schema examples against v0.1 contracts")
    parser.add_argument("--schemas", type=Path, default=SCHEMA_DIR)
    parser.add_argument("--examples", type=Path, default=EXAMPLE_DIR)
    parser.add_argument(
        "--force-fallback",
        action="store_true",
        help="Force the zero-dependency strict fallback validator even if jsonschema is installed.",
    )
    args = parser.parse_args()

    schemas = {path.name: load_json(path) for path in sorted(args.schemas.glob("*.schema.json"))}
    use_jsonschema = (not args.force_fallback) and Draft202012Validator is not None
    registry = _build_jsonschema_registry(schemas) if use_jsonschema else None
    backend = "jsonschema.Draft202012Validator" if use_jsonschema else "strict-fallback-draft202012"
    failures: list[str] = []

    for example_name, schema_name in EXAMPLES.items():
        example_path = args.examples / example_name
        schema = schemas.get(schema_name)

        if schema is None:
            failures.append(f"{schema_name}: schema not found")
            continue
        if not example_path.exists():
            failures.append(f"{example_name}: example not found")
            continue

        try:
            validate_document(
                load_json(example_path),
                schema_name,
                schemas,
                registry=registry,
                use_jsonschema=use_jsonschema,
            )
        except (json.JSONDecodeError, ValidationError) as exc:
            failures.append(f"{example_name}: {exc}")

    for example_name, (schema_name, expected_error) in INVALID_EXAMPLES.items():
        example_path = args.examples / example_name
        schema = schemas.get(schema_name)

        if schema is None:
            failures.append(f"{schema_name}: schema not found")
            continue
        if not example_path.exists():
            failures.append(f"{example_name}: invalid example not found")
            continue

        try:
            validate_document(
                load_json(example_path),
                schema_name,
                schemas,
                registry=registry,
                use_jsonschema=use_jsonschema,
            )
        except (json.JSONDecodeError, ValidationError) as exc:
            if expected_error not in str(exc):
                failures.append(f"{example_name}: expected {expected_error!r}, got {exc}")
        else:
            failures.append(f"{example_name}: expected validation failure")

    if failures:
        for failure in failures:
            print(f"FAIL {failure}", file=sys.stderr)
        return 1

    print(
        f"validated {len(EXAMPLES)} schema examples and {len(INVALID_EXAMPLES)} invalid fixtures "
        f"(backend={backend})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
