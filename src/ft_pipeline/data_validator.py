import json
from pathlib import Path


ALLOWED_LABELS = {"functional", "non_functional"}


def validate_jsonl_file(path) -> dict:
    jsonl_path = Path(path)
    total = 0
    invalid_labels = 0

    with jsonl_path.open("r", encoding="utf-8") as file_obj:
        for line in file_obj:
            if not line.strip():
                continue

            record = json.loads(line)
            total += 1

            if record.get("label") not in ALLOWED_LABELS:
                invalid_labels += 1

    return {
        "path": str(jsonl_path),
        "total": total,
        "invalid_labels": invalid_labels,
        "valid": invalid_labels == 0,
    }
