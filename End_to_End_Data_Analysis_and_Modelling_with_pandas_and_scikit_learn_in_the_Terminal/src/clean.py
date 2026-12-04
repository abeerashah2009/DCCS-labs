"""Clean and feature-engineer the Titanic passenger manifest.

Run from the project root: python src/clean.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

RAW = Path("data/raw/titanic.csv")
PORTS = Path("data/raw/ports.csv")
OUT = Path("data/processed/titanic_clean.csv")

TITLE_MAP = {"Mlle": "Miss", "Ms": "Miss", "Mme": "Mrs"}
COMMON_TITLES = {"Mr", "Mrs", "Miss", "Master"}
AGE_BINS = [0, 12, 18, 35, 60, 120]
AGE_LABELS = ["child", "teen", "young_adult", "adult", "senior"]


def load_ports(path: Path) -> pd.DataFrame:
    """Read the semicolon-delimited, decimal-comma port lookup file."""
    ports = pd.read_csv(path, sep=";", decimal=",")
    return ports


def add_title(df: pd.DataFrame) -> pd.DataFrame:
    """Extract the honorific from Name."""
    df = df.copy()
    df["Title"] = df["Name"].str.extract(
        r",\s*([^.]+)\.", expand=False
    ).str.strip()
    df["Title"] = df["Title"].replace(TITLE_MAP)
    df.loc[~df["Title"].isin(COMMON_TITLES), "Title"] = "Rare"
    return df


def impute(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing values. Requires the Title column."""
    df = df.copy()
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
    df["Age"] = df["Age"].fillna(
        df.groupby("Title")["Age"].transform("median")
    )
    df["Fare"] = df["Fare"].fillna(df["Fare"].median())
    return df


def engineer(df: pd.DataFrame) -> pd.DataFrame:
    """Create model-ready features."""
    df = df.copy()
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
    df["IsAlone"] = (df["FamilySize"] == 1).astype(int)
    df["HasCabin"] = df["Cabin"].notna().astype(int)
    df["Deck"] = df["Cabin"].fillna("U").astype(str).str[0]
    df["AgeBand"] = pd.cut(df["Age"], bins=AGE_BINS, labels=AGE_LABELS)
    df["LogFare"] = np.log1p(df["Fare"])
    return df


def merge_ports(df: pd.DataFrame, ports: pd.DataFrame) -> pd.DataFrame:
    """Attach port metadata; every passenger must keep exactly one row."""
    merged = df.merge(
        ports,
        how="left",
        left_on="Embarked",
        right_on="code",
        validate="many_to_one",
    )
    return merged.drop(columns=["code"])


def main() -> None:
    raw = pd.read_csv(RAW)
    ports = load_ports(PORTS)

    df = raw.pipe(add_title).pipe(impute).pipe(engineer)
    df = merge_ports(df, ports)
    df = df.drop(columns=["Cabin", "Ticket"])

    assert len(df) == len(raw) == 891, f"row count changed: {len(df)}"
    assert df["PassengerId"].is_unique, "duplicate passengers after merge"
    assert df["Age"].isna().sum() == 0, "Age still has missing values"
    assert df["Embarked"].isna().sum() == 0, "Embarked still has missing values"
    assert df["port_name"].isna().sum() == 0, "unmatched port codes"
    assert df["latitude"].dtype == "float64", "latitude is not numeric"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)

    print(f"Rows: {len(df)}  Columns: {df.shape[1]}")
    print(f"Remaining missing values: {int(df.isna().sum().sum())}")
    print("\nTitle counts:")
    print(df["Title"].value_counts().to_string())
    print("\nEmbarked counts:")
    print(df["Embarked"].value_counts().to_string())
    print("\nMedian age by Title:")
    print(df.groupby("Title")["Age"].median().round(1).to_string())
    print(f"\nTravelling alone: {df['IsAlone'].sum()}  With cabin record: {df['HasCabin'].sum()}")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
