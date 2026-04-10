from pathlib import Path
import json
from ft_pipeline.config import load_config
from ft_pipeline.dashboard import build_dashboard
from ft_pipeline.run_pipeline import run_smoke


def test_load_config_reads_baseline():
    config_path = Path(__file__).resolve().parents[1] / "configs" / "baseline.json"
    config = load_config(config_path)
    assert config["epochs"] >= 1
    assert config["seed"] == 42


def test_pipeline_smoke_generates_artifacts(tmp_path: Path):
    run_dir = run_smoke(tmp_path)
    assert run_dir == tmp_path / "runs" / "smoke-run"
    assert (run_dir / "metrics_epoch.csv").exists()
    assert (run_dir / "test_metrics.json").exists()
    metrics_csv = (run_dir / "metrics_epoch.csv").read_text(encoding="utf-8")
    assert "epoch,loss" in metrics_csv
    payload = json.loads((run_dir / "test_metrics.json").read_text(encoding="utf-8"))
    assert "accuracy" in payload
    assert "confusion_matrix" in payload


def test_build_dashboard_creates_html(tmp_path: Path):
    run_dir = tmp_path / "smoke-run"
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "metrics_epoch.csv").write_text("epoch,loss\n1,0.5\n", encoding="utf-8")

    output_path = build_dashboard(run_dir, tmp_path / "dashboard")

    assert output_path.exists()
    assert output_path.suffix == ".html"
    assert output_path.name == "smoke-run.html"
    html = output_path.read_text(encoding="utf-8")
    assert "Run ID: smoke-run" in html


def test_readme_mentions_colab_and_9router():
    readme_path = Path(__file__).resolve().parents[1] / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    assert "Google Colab" in readme
    assert "9router" in readme
