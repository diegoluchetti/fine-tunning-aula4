from ft_pipeline.evaluator import compute_metrics


def test_compute_metrics_returns_required_keys():
    y_true = ["functional", "non_functional", "functional"]
    y_pred = ["functional", "functional", "functional"]

    metrics = compute_metrics(y_true, y_pred)

    assert {"accuracy", "confusion_matrix"}.issubset(metrics.keys())
