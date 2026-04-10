# Requirements Classifier Fine-Tuning

This repository contains a minimal fine-tuning pipeline and smoke tests.

## Run Fine-Tuning with Google Colab

1. Open `notebooks/colab_finetune_runner.ipynb` in Google Colab.
2. In Colab, set runtime to Python 3 and enable GPU when available.
3. Install dependencies in a cell, for example:
   `!pip install -e .`
4. Run notebook cells to execute the smoke pipeline and generate artifacts.

## Run Fine-Tuning with 9router

1. Ensure your project files are available in your 9router workspace.
2. Start a Python environment with the required dependencies installed.
3. Execute the current smoke pipeline entrypoint:
   `python -c "from ft_pipeline.run_pipeline import run_smoke; from pathlib import Path; print(run_smoke(Path('.')))" `
4. Review generated artifacts under the run output directory.
