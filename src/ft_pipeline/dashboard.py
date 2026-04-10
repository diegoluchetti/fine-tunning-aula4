from pathlib import Path


def build_dashboard(run_dir: Path | str, dashboard_root: Path | str) -> Path:
    run_dir = Path(run_dir)
    dashboard_root = Path(dashboard_root)
    dashboard_root.mkdir(parents=True, exist_ok=True)
    output_path = dashboard_root / f"{run_dir.name}.html"

    html = (
        "<!doctype html>\n"
        "<html><head><meta charset='utf-8'><title>FT Dashboard</title></head>\n"
        "<body><h1>Dashboard</h1>\n"
        f"<p>Run ID: {run_dir.name}</p>\n"
        f"<p>Run directory: {run_dir}</p>\n"
        "</body></html>\n"
    )
    output_path.write_text(html, encoding="utf-8")
    return output_path
