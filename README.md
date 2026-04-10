# Requirements Classifier Fine-Tuning

This repository contains a minimal fine-tuning pipeline and smoke tests.

## Run Fine-Tuning with Google Colab

1. Open `notebooks/colab_finetune_runner.ipynb` in Google Colab.
2. In Colab, set runtime to Python 3 and enable GPU when available.
3. Add `src` to Python path in a notebook cell:
   `import sys; sys.path.insert(0, "src")`
4. Run notebook cells to execute the smoke pipeline and generate artifacts.

## Run Fine-Tuning with 9router

1. Ensure your project files are available in your 9router workspace.
2. Start a Python environment with the required dependencies installed.
3. Execute the current smoke pipeline entrypoint:
   `python -c "import sys; sys.path.insert(0, 'src'); from ft_pipeline.run_pipeline import run_smoke; from pathlib import Path; print(run_smoke(Path('.')))" `
4. Review generated artifacts under the run output directory.

## Verification Gate and Release Readiness Checklist

Use this checklist before marking the task as complete:

1. Run `pytest tests -v` (canonical gate command).
   - PASS criteria: exit code `0` and summary reports all tests passed.
2. Run `pytest tests/test_data_validator.py -v`
3. Run `pytest tests/test_dataset_loader.py -v`
4. Run `pytest tests/test_evaluator.py -v`
5. Run `pytest tests/test_pipeline_smoke.py -v`
6. Run smoke pipeline and capture run directory:
   - `python -c "import sys; sys.path.insert(0, 'src'); from ft_pipeline.run_pipeline import run_smoke; from pathlib import Path; print(run_smoke(Path('.')))" `
   - PASS criteria: command prints `runs/<run_id>` and exits with code `0`.
7. Build dashboard for same run:
   - `python -c "import sys; sys.path.insert(0, 'src'); from pathlib import Path; from ft_pipeline.dashboard import build_dashboard; print(build_dashboard(Path('runs/smoke-run'), Path('dashboard')))" `
8. Confirm artifacts exist for same `run_id`:
   - `runs/<run_id>/metrics_epoch.csv`
   - `runs/<run_id>/test_metrics.json`
   - `dashboard/<run_id>.html`
9. Validate `test_metrics.json` has required keys:
   - `accuracy`
   - `confusion_matrix`
   - PASS criteria: both keys present and file is valid JSON.
