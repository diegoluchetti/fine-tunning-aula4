from pathlib import Path

from ft_pipeline.trainer import write_smoke_artifacts


def run_smoke(root: Path) -> Path:
    run_dir = root / "runs" / "smoke-run"
    write_smoke_artifacts(run_dir)
    return run_dir
