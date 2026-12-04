"""Render exhibit figures to PNG without a display."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

FIG_DIR = Path("reports/figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid", context="notebook")
ORDER = ["died", "survived"]

df = pd.read_csv("data/processed/titanic_clean.csv")
raw = pd.read_csv("data/raw/titanic.csv")
for frame in (df, raw):
    frame["Outcome"] = frame["Survived"].map({0: "died", 1: "survived"})

def save(fig, name):
    path = FIG_DIR / name
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    print(f"saved {path}")

fig, ax = plt.subplots(figsize=(8, 5))
sns.barplot(data=df, x="Pclass", y="Survived", hue="Sex", errorbar=("ci", 95), seed=42, ax=ax)
ax.set(title="Survival rate by class and sex (95% CI)", xlabel="Passenger class",
       ylabel="Survival rate", ylim=(0, 1))
save(fig, "01_survival_by_class_sex.png")

fig, ax = plt.subplots(figsize=(8, 5))
sns.histplot(data=raw.dropna(subset=["Age"]), x="Age", hue="Outcome", hue_order=ORDER,
             bins=30, stat="density", common_norm=False, element="step", ax=ax)
ax.set(title="Age distribution by outcome (known ages only)", xlabel="Age (years)")
save(fig, "02_age_distribution.png")

cols = ["Survived", "Pclass", "Age", "SibSp", "Parch", "LogFare", "FamilySize", "IsAlone", "HasCabin"]
fig, ax = plt.subplots(figsize=(9, 7))
sns.heatmap(df[cols].corr(), annot=True, fmt=".2f", cmap="vlag", center=0, vmin=-1, vmax=1, ax=ax)
ax.set_title("Pearson correlation of numeric features")
save(fig, "03_correlation_heatmap.png")

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
sns.boxplot(data=df, x="Pclass", y="LogFare", hue="Outcome", hue_order=ORDER, ax=axes[0])
axes[0].set(title="log(1 + Fare) by class and outcome", xlabel="Passenger class")
sns.countplot(data=df, x="Title", hue="Outcome", hue_order=ORDER,
              order=["Mr", "Miss", "Mrs", "Master", "Rare"], ax=axes[1])
axes[1].set(title="Passengers by title and outcome", ylabel="Passengers")
save(fig, "04_fare_and_title.png")

fig, ax = plt.subplots(figsize=(8, 5))
sns.pointplot(data=df, x="FamilySize", y="Survived", errorbar=None, ax=ax)
ax.set(title="Survival rate by family size", xlabel="Family size (SibSp + Parch + 1)",
       ylabel="Survival rate", ylim=(0, 1))
save(fig, "05_survival_by_family_size.png")

print("\nData behind figure 5 (survival rate by family size):")
print(df.groupby("FamilySize")["Survived"].mean().round(3).to_string())
