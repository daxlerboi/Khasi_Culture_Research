#!/usr/bin/env python3
"""Validate Khasi Culture Research JSONL metadata and cross-references."""
from __future__ import annotations
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "metadata"

def load_schema(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        schema = json.load(handle)
    Draft202012Validator.check_schema(schema)
    return schema

def read_jsonl(path: Path, schema: dict) -> list[dict]:
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    records: list[dict] = []
    if not path.exists():
        raise ValueError(f"Missing metadata file: {path.relative_to(ROOT)}")
    for line_number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            record = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path.name}:{line_number}: invalid JSON: {exc}") from exc
        errors = sorted(validator.iter_errors(record), key=lambda error: list(error.path))
        if errors:
            details = "; ".join(f"{'.'.join(map(str, error.path)) or '<root>'}: {error.message}" for error in errors)
            raise ValueError(f"{path.name}:{line_number}: {details}")
        records.append(record)
    return records

def ensure_unique(records: list[dict], label: str) -> set[str]:
    seen: set[str] = set()
    for record in records:
        identifier = record["id"]
        if identifier in seen:
            raise ValueError(f"Duplicate {label} ID: {identifier}")
        seen.add(identifier)
    return seen

def main() -> int:
    try:
        sources = read_jsonl(META / "sources.jsonl", load_schema(META / "schemas/source.schema.json"))
        glossary = read_jsonl(META / "glossary.jsonl", load_schema(META / "schemas/glossary.schema.json"))
        source_ids = ensure_unique(sources, "source")
        ensure_unique(glossary, "glossary")
        for source in sources:
            for related_id in source.get("related_source_ids", []):
                if related_id not in source_ids:
                    raise ValueError(f"{source['id']} references missing source {related_id}")
        for entry in glossary:
            for source_id in entry.get("source_ids", []):
                if source_id not in source_ids:
                    raise ValueError(f"{entry['id']} references missing source {source_id}")
        print(f"Metadata valid: {len(sources)} sources, {len(glossary)} glossary entries.")
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Metadata validation failed: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
