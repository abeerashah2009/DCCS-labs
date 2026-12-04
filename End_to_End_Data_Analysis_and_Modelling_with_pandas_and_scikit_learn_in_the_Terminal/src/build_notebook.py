from pathlib import Path
from textwrap import dedent
import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

def code(src, tags=None):
    cell = new_code_cell(dedent(src).strip())
    if tags:
        cell.metadata["tags"] = tags
    return cell

def md(src):
    return new_markdown_cell(dedent(src).strip())

nb = new_notebook()
nb.metadata["kernelspec"] = {
    "name": "ds-lab",
    "display_name": "Python 3.12 (ds-lab)",
    "language": "python"
}
nb.metadata["language_info"] = {"name": "python"}
nb.cells = [
    md("# Titanic survival model: hold-out evaluation report\nAutomatically generated parameterised report."),
    code("""
model_path = "models/titanic_rf.joblib"
meta_path = "models/titanic_rf.json"
data_path = "data/processed/titanic_clean.csv"
threshold = 0.5
run_label = "default"
""", tags=["parameters"]),
    code("""
%matplotlib inline
import json, joblib, matplotlib.pyplot as plt, pandas as pd
from sklearn.metrics import (ConfusionMatrixDisplay, RocCurveDisplay,
 accuracy_score, classification_report, f1_score, precision_score,
 recall_score, roc_auc_score)
"""),
    code("""
model = joblib.load(model_path)
with open(meta_path) as fh:
    meta = json.load(fh)
df = pd.read_csv(data_path)
test = df[df["PassengerId"].isin(meta["test_passenger_ids"])]
X_test, y_test = test[meta["features"]], test["Survived"]
proba = model.predict_proba(X_test)[:, 1]
pred = (proba >= threshold).astype(int)
print(f"Run label: {run_label}")
print(f"Model sklearn {meta['sklearn_version']}")
print(f"Hold-out passengers: {len(test)} threshold: {threshold}")
"""),
    md("## Metrics at the chosen threshold"),
    code("""
summary = pd.Series({
 "accuracy": accuracy_score(y_test, pred),
 "precision": precision_score(y_test, pred, zero_division=0),
 "recall": recall_score(y_test, pred),
 "f1": f1_score(y_test, pred),
 "roc_auc": roc_auc_score(y_test, proba)
}).round(3)
summary
"""),
    code('print(classification_report(y_test, pred, target_names=["died", "survived"]))'),
    md("## Confusion matrix and ROC curve"),
    code("""
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
ConfusionMatrixDisplay.from_predictions(
 y_test, pred, display_labels=["died", "survived"],
 ax=axes[0], colorbar=False)
RocCurveDisplay.from_predictions(y_test, proba, ax=axes[1])
axes[1].plot([0, 1], [0, 1], "k--", linewidth=1)
plt.tight_layout()
plt.show()
"""),
    md("## Threshold trade-off"),
    code("""
rows = []
for t in [0.3, 0.4, 0.5, 0.6, 0.7]:
 p = (proba >= t).astype(int)
 rows.append({"threshold": t,
 "precision": precision_score(y_test, p, zero_division=0),
 "recall": recall_score(y_test, p), "f1": f1_score(y_test, p)})
pd.DataFrame(rows).round(3)
"""),
    code("""
out = {"run_label": run_label, "threshold": threshold, **summary.to_dict()}
with open(f"reports/report_metrics_{run_label}.json", "w") as fh:
 json.dump(out, fh, indent=2)
print(json.dumps(out, indent=2))
""")
]
nbformat.validate(nb)
Path("notebooks").mkdir(exist_ok=True)
nbformat.write(nb, "notebooks/report_template.ipynb")
print(f"Wrote notebooks/report_template.ipynb with {len(nb.cells)} cells")
