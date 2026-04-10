from pathlib import Path
import shutil

from ft_pipeline.trainer import write_smoke_artifacts


def run_smoke(root: Path | str) -> Path:
    root = Path(root)
    run_dir = root / "runs" / "smoke-run"
    if run_dir.exists():
        shutil.rmtree(run_dir)
    write_smoke_artifacts(run_dir)
    return run_dir
