import csv
import json
from pathlib import Path


def write_smoke_artifacts(run_dir: Path | str) -> None:
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)

    metrics_path = run_dir / "metrics_epoch.csv"
    with metrics_path.open("w", newline="", encoding="utf-8") as metrics_file:
        writer = csv.DictWriter(metrics_file, fieldnames=["epoch", "loss"])
        writer.writeheader()
        writer.writerow({"epoch": 1, "loss": 0.0})

    test_metrics_path = run_dir / "test_metrics.json"
    payload = {
        "accuracy": 1.0,
        "confusion_matrix": [[1, 0], [0, 1]],
    }
    test_metrics_path.write_text(json.dumps(payload), encoding="utf-8")
