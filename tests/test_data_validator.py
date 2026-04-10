import json

from ft_pipeline.data_validator import validate_jsonl_file


def test_validator_rejects_invalid_label(tmp_path):
    data_file = tmp_path / "invalid.jsonl"
    data_file.write_text(
        json.dumps({"text": "x", "label": "other"}) + "\n",
        encoding="utf-8",
    )

    result = validate_jsonl_file(data_file)

    assert result["invalid_labels"] == 1
    assert result["valid"] is False


def test_validator_accepts_known_labels(tmp_path):
    data_file = tmp_path / "valid.jsonl"
    data_file.write_text(
        json.dumps({"text": "x", "label": "functional"}) + "\n",
        encoding="utf-8",
    )

    result = validate_jsonl_file(data_file)

    assert result["valid"] is True
