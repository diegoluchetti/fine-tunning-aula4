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


def test_validator_handles_malformed_json_line(tmp_path):
    data_file = tmp_path / "malformed.jsonl"
    data_file.write_text(
        '{"text": "ok", "label": "functional"}\n{"text": "broken", "label":\n',
        encoding="utf-8",
    )

    result = validate_jsonl_file(data_file)

    assert result["total"] == 2
    assert result["valid"] is False


def test_validator_handles_non_object_json_line(tmp_path):
    data_file = tmp_path / "non_object.jsonl"
    data_file.write_text(
        json.dumps({"text": "ok", "label": "functional"})
        + "\n"
        + json.dumps(["not", "an", "object"])
        + "\n",
        encoding="utf-8",
    )

    result = validate_jsonl_file(data_file)

    assert result["total"] == 2
    assert result["valid"] is False


def test_validator_ignores_blank_lines(tmp_path):
    data_file = tmp_path / "blank_lines.jsonl"
    data_file.write_text(
        "\n\n" + json.dumps({"text": "x", "label": "functional"}) + "\n\n",
        encoding="utf-8",
    )

    result = validate_jsonl_file(data_file)

    assert result["total"] == 1
    assert result["valid"] is True


def test_validator_marks_empty_file_invalid(tmp_path):
    data_file = tmp_path / "empty.jsonl"
    data_file.write_text("", encoding="utf-8")

    result = validate_jsonl_file(data_file)

    assert result["total"] == 0
    assert result["valid"] is False
