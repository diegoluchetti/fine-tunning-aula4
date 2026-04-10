from pathlib import Path
from ft_pipeline.config import load_config


def test_load_config_reads_baseline():
    config_path = Path(__file__).resolve().parents[1] / "configs" / "baseline.json"
    config = load_config(config_path)
    assert config["epochs"] >= 1
    assert config["seed"] == 42
