#!/usr/bin/env python3
"""Profile and clean NYC taxi CSV, then produce Elasticsearch Bulk NDJSON."""
import json
from pathlib import Path
import pandas as pd

SRC = Path("data/taxis.csv")
CLEAN_CSV = Path("data/taxis_clean.csv")
NDJSON = Path("data/taxis.ndjson")
COUNT_FILE = Path("data/expected_count.txt")
INDEX = "taxi-trips-2019.03"
TS_FMT = "%Y-%m-%dT%H:%M:%S"
TEXT_COLS = ["color", "payment", "pickup_zone", "dropoff_zone",
             "pickup_borough", "dropoff_borough"]

df = pd.read_csv(SRC)
print(f"Loaded {len(df)} rows x {df.shape[1]} columns from {SRC}")
print("\nColumn types:")
print(df.dtypes.to_string())

missing = df.isna().sum()
print("\nMissing values (non-zero only):")
print(missing[missing > 0].to_string())

print("\nNumeric summary:")
print(df[["passengers", "distance", "fare", "tip", "tolls", "total"]]
      .describe().round(2).to_string())

print("\nTrips by colour:")
print(df["color"].value_counts().to_string())

df["pickup"] = pd.to_datetime(df["pickup"], format="%Y-%m-%d %H:%M:%S")
df["dropoff"] = pd.to_datetime(df["dropoff"], format="%Y-%m-%d %H:%M:%S")
for col in TEXT_COLS:
    df[col] = df[col].str.strip()

rules = {
    "dropoff before pickup": df["dropoff"] < df["pickup"],
    "negative fare or total": (df["fare"] < 0) | (df["total"] < 0),
    "trip longer than 6 hours":
        (df["dropoff"] - df["pickup"]) > pd.Timedelta(hours=6),
}
bad = pd.Series(False, index=df.index)
print()
for name, mask in rules.items():
    print(f"Rule '{name}': {int(mask.sum())} rows flagged")
    bad |= mask

df = df[~bad].sort_values("pickup", kind="stable").reset_index(drop=True)
df.insert(0, "trip_id", [f"trip-{i:05d}" for i in range(1, len(df) + 1)])
print(f"\nKept {len(df)} rows after cleaning")

def to_native(value):
    if isinstance(value, pd.Timestamp):
        return value.strftime(TS_FMT)
    if hasattr(value, "item"):
        return value.item()
    return value

with NDJSON.open("w") as fh:
    for rec in df.to_dict(orient="records"):
        doc = {k: to_native(v) for k, v in rec.items() if not pd.isna(v)}
        fh.write(json.dumps({"index": {"_index": INDEX, "_id": doc["trip_id"]}}) + "\n")
        fh.write(json.dumps(doc) + "\n")

out = df.copy()
out["pickup"] = out["pickup"].dt.strftime(TS_FMT)
out["dropoff"] = out["dropoff"].dt.strftime(TS_FMT)
out.to_csv(CLEAN_CSV, index=False)
COUNT_FILE.write_text(f"{len(df)}\n")
print(f"Wrote {NDJSON} ({2 * len(df)} lines), {CLEAN_CSV} and {COUNT_FILE}")
