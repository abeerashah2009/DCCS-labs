#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/.venv/bin:$PATH"
export MPLBACKEND=Agg

step() { printf '\n==> %s\n' "$*"; }

step "Verify raw data"; sha256sum -c data/raw/SHA256SUMS
step "Clean"; python src/clean.py
step "Explore"; python src/explore.py > reports/explore.txt
step "Plots"; python src/plots.py
step "Cross-validate"; python src/train.py
step "Tune"; python src/tune.py
step "Predict"; python src/predict.py data/new/new_passengers.csv reports/predictions.csv
step "Regression"; python src/regression.py
step "Clustering"; python src/cluster.py
step "Build notebook"; python src/build_notebook.py
step "Execute report"; papermill notebooks/report_template.ipynb reports/report_default.ipynb -k ds-lab --cwd "$PWD"
step "Render HTML"; jupyter nbconvert --to html --no-input reports/report_default.ipynb --output-dir reports --output titanic_report
step "Render Markdown"; jupyter nbconvert --to markdown --no-input reports/report_default.ipynb --output-dir reports --output titanic_report

echo
echo "Pipeline finished OK"
