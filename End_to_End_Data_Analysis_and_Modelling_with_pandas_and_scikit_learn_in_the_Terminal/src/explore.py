"""Descriptive statistics and hypothesis tests for the museum exhibit."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

df = pd.read_csv("data/processed/titanic_clean.csv")
raw = pd.read_csv("data/raw/titanic.csv")
results = {}

print("=== Descriptive statistics ===")
print(df[["Age", "Fare", "FamilySize"]].describe().round(2).to_string())

print("\n=== Survival by sex ===")
print(df.groupby("Sex")["Survived"].agg(["count", "mean"]).round(3).to_string())

print("\n=== Survival rate: Sex x Pclass (pivot table) ===")
pivot = df.pivot_table(index="Sex", columns="Pclass", values="Survived", aggfunc="mean")
print(pivot.round(3).to_string())

print("\n=== Outcome share by Title (row-normalised crosstab) ===")
print(pd.crosstab(df["Title"], df["Survived"], normalize="index").round(3).to_string())

print("\n=== NumPy summaries ===")
survived = df["Survived"].to_numpy()
fare = df["Fare"].to_numpy()
print("Overall survival rate:", round(float(np.mean(survived)), 3))
print("Fare percentiles 25/50/75/99:", np.round(np.percentile(fare, [25, 50, 75, 99]), 2))
z = (fare - fare.mean()) / fare.std(ddof=1)
print("Fares with |z| > 3:", int(np.sum(np.abs(z) > 3)))
print("Pearson r(Fare, Survived):", round(float(np.corrcoef(fare, survived)[0, 1]), 3))

print("\n=== Hypothesis tests (alpha = 0.05) ===")
ct_sex = pd.crosstab(df["Sex"], df["Survived"])
chi2, p, dof, _ = stats.chi2_contingency(ct_sex)
cramers_v = np.sqrt(chi2 / (ct_sex.to_numpy().sum() * (min(ct_sex.shape) - 1)))
results.update(chi2_sex=float(chi2), p_sex=float(p), cramers_v_sex=float(cramers_v))
print(f"Chi-square Sex vs Survived:    chi2={chi2:.3f} dof={dof} p={p:.3e} Cramer's V={cramers_v:.3f}")

ct_class = pd.crosstab(df["Pclass"], df["Survived"])
chi2, p, dof, _ = stats.chi2_contingency(ct_class)
results.update(chi2_pclass=float(chi2), p_pclass=float(p))
print(f"Chi-square Pclass vs Survived: chi2={chi2:.3f} dof={dof} p={p:.3e}")

mw = stats.mannwhitneyu(
    df.loc[df["Survived"] == 1, "Fare"],
    df.loc[df["Survived"] == 0, "Fare"],
    alternative="two-sided"
)
results.update(mw_fare_u=float(mw.statistic), mw_fare_p=float(mw.pvalue))
print(f"Mann-Whitney Fare (survived vs died): U={mw.statistic:.1f} p={mw.pvalue:.3e}")

ages = raw.dropna(subset=["Age"])
tt = stats.ttest_ind(
    ages.loc[ages["Survived"] == 1, "Age"],
    ages.loc[ages["Survived"] == 0, "Age"],
    equal_var=False
)
results.update(welch_age_t=float(tt.statistic), welch_age_p=float(tt.pvalue))
print(f"Welch t-test Age (raw ages):   t={tt.statistic:.3f} p={tt.pvalue:.3f}")

pb = stats.pointbiserialr(survived, df["LogFare"])
results.update(
    pointbiserial_logfare_r=float(pb.statistic),
    pointbiserial_logfare_p=float(pb.pvalue)
)
print(f"Point-biserial r(LogFare, Survived): r={pb.statistic:.3f} p={pb.pvalue:.3e}")

ct_emb = pd.crosstab(df["Embarked"], df["Survived"])
chi2, p, dof, _ = stats.chi2_contingency(ct_emb)
results["p_embarked"] = float(p)
results["dof_embarked"] = int(dof)
print(f"Chi-square Embarked vs Survived: chi2={chi2:.3f} dof={dof} p={p:.3e}")

Path("reports").mkdir(exist_ok=True)
Path("reports/stats.json").write_text(json.dumps(results, indent=2))
print("\nWrote reports/stats.json")
