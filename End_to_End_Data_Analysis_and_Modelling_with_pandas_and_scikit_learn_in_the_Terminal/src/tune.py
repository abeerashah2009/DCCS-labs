"""Tune a random forest, evaluate once on the hold-out set, and persist it."""
import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import pandas as pd
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix,
                             f1_score, precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline

from train import FEATURES, RANDOM_STATE, build_preprocessor, load_xy, split

MODEL_PATH = Path("models/titanic_rf.joblib")
META_PATH = Path("models/titanic_rf.json")
THRESHOLD = 0.5


def main():
    df, X, y = load_xy()
    X_train, X_test, y_train, y_test = split(X, y)

    pipe = Pipeline([("prep", build_preprocessor()),
                     ("model", RandomForestClassifier(n_estimators=200, random_state=RANDOM_STATE, n_jobs=1))])
    grid = {"model__max_depth": [4, 6, 8, None],
            "model__min_samples_leaf": [1, 3, 5],
            "model__max_features": ["sqrt", 0.5]}
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    search = GridSearchCV(pipe, grid, scoring="roc_auc", cv=cv, n_jobs=-1, refit=True, verbose=1)
    search.fit(X_train, y_train)
    print(f"Best CV ROC AUC: {search.best_score_:.4f}")
    print(f"Best params: {search.best_params_}")

    best = search.best_estimator_
    proba = best.predict_proba(X_test)[:, 1]
    pred = (proba >= THRESHOLD).astype(int)
    metrics = {"test_accuracy": accuracy_score(y_test, pred),
               "test_precision": precision_score(y_test, pred),
               "test_recall": recall_score(y_test, pred),
               "test_f1": f1_score(y_test, pred),
               "test_roc_auc": roc_auc_score(y_test, proba)}
    print("\nHold-out metrics:", {k: round(v, 3) for k, v in metrics.items()})
    print("\nConfusion matrix [[TN FP] [FN TP]]:")
    print(confusion_matrix(y_test, pred))
    print()
    print(classification_report(y_test, pred, target_names=["died", "survived"]))

    perm = permutation_importance(best, X_test, y_test, scoring="roc_auc",
                                  n_repeats=10, random_state=RANDOM_STATE, n_jobs=-1)
    imp = pd.Series(perm.importances_mean, index=FEATURES).sort_values(ascending=False)
    print("Permutation importance (mean drop in hold-out ROC AUC):")
    print(imp.round(4).head(6).to_string())

    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(best, MODEL_PATH)
    meta = {"created_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "sklearn_version": sklearn.__version__,
            "features": FEATURES,
            "threshold": THRESHOLD,
            "best_params": search.best_params_,
            "cv_roc_auc": search.best_score_,
            **metrics,
            "permutation_importance": imp.round(4).to_dict(),
            "test_passenger_ids": df.loc[X_test.index, "PassengerId"].astype(int).tolist()}
    META_PATH.write_text(json.dumps(meta, indent=2))
    print(f"\nSaved {MODEL_PATH} and {META_PATH}")


if __name__ == "__main__":
    main()
