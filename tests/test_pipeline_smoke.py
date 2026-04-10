from pathlib import Path
import json
from ft_pipeline.config import load_config
from ft_pipeline.run_pipeline import run_smoke


def test_load_config_reads_baseline():
    config_path = Path(__file__).resolve().parents[1] / "configs" / "baseline.json"
    config = load_config(config_path)
    assert config["epochs"] >= 1
    assert config["seed"] == 42


def test_pipeline_smoke_generates_artifacts(tmp_path: Path):
    run_dir = run_smoke(tmp_path)
    assert (run_dir / "metrics_epoch.csv").exists()
    assert (run_dir / "test_metrics.json").exists()
    payload = json.loads((run_dir / "test_metrics.json").read_text(encoding="utf-8"))
    assert "accuracy" in payload
