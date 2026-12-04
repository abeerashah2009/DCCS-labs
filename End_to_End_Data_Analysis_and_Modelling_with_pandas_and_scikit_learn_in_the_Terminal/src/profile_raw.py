"""Quick data-quality profile of the raw manifest."""
import pandas as pd

df = pd.read_csv("data/raw/titanic.csv")
print("Shape:", df.shape)
print("\nData types:")
print(df.dtypes.to_string())

missing = df.isna().sum()
report = pd.DataFrame({
    "missing": missing,
    "pct": (missing / len(df) * 100).round(1)
})
print("\nMissing values (count and %):")
print(report[report["missing"] > 0].sort_values(
    "missing", ascending=False
).to_string())

print("\nDuplicate PassengerId values:",
      int(df["PassengerId"].duplicated().sum()))
print("Target balance (Survived):")
print(df["Survived"].value_counts(normalize=True).round(3).to_string())
