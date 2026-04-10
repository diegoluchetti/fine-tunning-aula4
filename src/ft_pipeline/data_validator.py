import json
from pathlib import Path


ALLOWED_LABELS = {"functional", "non_functional"}


def validate_jsonl_file(path) -> dict:
    jsonl_path = Path(path)
    total = 0
    invalid_labels = 0
    format_errors = 0
    non_object_records = 0

    with jsonl_path.open("r", encoding="utf-8") as file_obj:
        for line in file_obj:
            if not line.strip():
                continue

            total += 1
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                format_errors += 1
                continue

            if not isinstance(record, dict):
                non_object_records += 1
                continue

            if record.get("label") not in ALLOWED_LABELS:
                invalid_labels += 1

    invalid_records = invalid_labels + format_errors + non_object_records
    return {
        "path": str(jsonl_path),
        "total": total,
        "invalid_labels": invalid_labels,
        "format_errors": format_errors,
        "non_object_records": non_object_records,
        "valid": total > 0 and invalid_records == 0,
    }
