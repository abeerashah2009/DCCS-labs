"""Score new passengers with the persisted Titanic model."""
import argparse
import json
import sys
from pathlib import Path

import joblib
import pandas as pd

from clean import add_title, engineer

MODEL = Path("models/titanic_rf.joblib")
META = Path("models/titanic_rf.json")
REQUIRED = ["PassengerId", "Pclass", "Name", "Sex", "Age", "SibSp", "Parch", "Fare", "Cabin", "Embarked"]


def prepare(raw: pd.DataFrame) -> pd.DataFrame:
    missing = [c for c in REQUIRED if c not in raw.columns]
    if missing:
        sys.exit(f"ERROR: input is missing columns: {missing}")
    return raw.pipe(add_title).pipe(engineer)


def main():
    parser = argparse.ArgumentParser(description="Score new passengers with the Titanic survival model.")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--threshold", type=float, default=None)
    args = parser.parse_args()

    model = joblib.load(MODEL)
    meta = json.loads(META.read_text())
    features = meta["features"]
    threshold = args.threshold if args.threshold is not None else meta["threshold"]

    df = prepare(pd.read_csv(args.input))

    proba = model.predict_proba(df[features])[:, 1]

    out = pd.DataFrame({
        "PassengerId": df["PassengerId"],
        "Name": df["Name"],
        "survival_probability": proba.round(3),
        "predicted": (proba >= threshold).astype(int)
    })

    args.output.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(args.output, index=False)
    print(f"Threshold: {threshold}")
    print(out.to_string(index=False))


if __name__ == "__main__":
    main()
