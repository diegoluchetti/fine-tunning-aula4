from ft_pipeline.evaluator import compute_metrics
import pytest


def test_compute_metrics_returns_required_keys():
    y_true = ["functional", "non_functional", "functional"]
    y_pred = ["functional", "functional", "functional"]

    metrics = compute_metrics(y_true, y_pred)

    required_keys = {
        "accuracy",
        "precision_macro",
        "recall_macro",
        "f1_macro",
        "confusion_matrix",
        "labels",
    }
    assert required_keys.issubset(metrics.keys())
    assert metrics["labels"] == ["functional", "non_functional"]
    assert len(metrics["confusion_matrix"]) == 2
    assert len(metrics["confusion_matrix"][0]) == 2
    assert len(metrics["confusion_matrix"][1]) == 2


def test_compute_metrics_raises_for_unknown_labels():
    y_true = ["functional", "security"]
    y_pred = ["functional", "functional"]

    with pytest.raises(ValueError, match="security"):
        compute_metrics(y_true, y_pred)
