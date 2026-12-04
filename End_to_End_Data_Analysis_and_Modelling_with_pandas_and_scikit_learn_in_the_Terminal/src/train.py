"""Compare classifiers using leakage-free stratified cross-validation."""
import warnings
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.exceptions import UndefinedMetricWarning
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA = Path("data/processed/titanic_clean.csv")
TARGET = "Survived"
NUMERIC = ["Age", "SibSp", "Parch", "LogFare", "FamilySize"]
CATEGORICAL = ["Pclass", "Sex", "Embarked", "Title", "Deck"]
BINARY = ["IsAlone", "HasCabin"]
FEATURES = NUMERIC + CATEGORICAL + BINARY
RANDOM_STATE = 42


def load_xy(path=DATA):
    df = pd.read_csv(path)
    return df, df[FEATURES], df[TARGET]


def split(X, y):
    return train_test_split(X, y, test_size=0.2, stratify=y, random_state=RANDOM_STATE)


def build_preprocessor():
    numeric = Pipeline([("impute", SimpleImputer(strategy="median")),
                        ("scale", StandardScaler())])
    categorical = Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                            ("onehot", OneHotEncoder(handle_unknown="ignore"))])
    return ColumnTransformer([("num", numeric, NUMERIC),
                              ("cat", categorical, CATEGORICAL),
                              ("bin", "passthrough", BINARY)])


def candidate_models():
    return {
        "dummy_most_frequent": DummyClassifier(strategy="most_frequent"),
        "logistic_regression": LogisticRegression(max_iter=1000),
        "knn_15": KNeighborsClassifier(n_neighbors=15),
        "random_forest": RandomForestClassifier(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1),
    }


def main():
    warnings.filterwarnings("ignore", category=UndefinedMetricWarning)
    _, X, y = load_xy()
    X_train, X_test, y_train, y_test = split(X, y)
    print(f"Train: {X_train.shape}  Test: {X_test.shape}")
    print(f"Train survival rate: {y_train.mean():.3f}  Test survival rate: {y_test.mean():.3f}\n")

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    rows = []
    for name, model in candidate_models().items():
        pipe = Pipeline([("prep", build_preprocessor()), ("model", model)])
        s = cross_validate(pipe, X_train, y_train, cv=cv,
                           scoring=["accuracy", "f1", "roc_auc"])
        rows.append({"model": name,
                     "accuracy": s["test_accuracy"].mean(),
                     "accuracy_std": s["test_accuracy"].std(),
                     "f1": s["test_f1"].mean(),
                     "roc_auc": s["test_roc_auc"].mean()})

    results = pd.DataFrame(rows).sort_values("roc_auc", ascending=False)
    print(results.round(3).to_string(index=False))
    Path("reports").mkdir(exist_ok=True)
    results.to_csv("reports/cv_results.csv", index=False)
    print("\nWrote reports/cv_results.csv")


if __name__ == "__main__":
    main()
