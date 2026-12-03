#!/usr/bin/env python3
"""Borough analytics: Elasticsearch aggregations cross-checked against pandas."""
import os
import sys
from pathlib import Path

import pandas as pd
from elasticsearch import Elasticsearch, helpers

ES_URL = os.environ.get("ES_URL", "http://localhost:9200")
es = Elasticsearch(
    ES_URL,
    basic_auth=("elastic", os.environ["ELASTIC_PASSWORD"]),
    request_timeout=30,
)
REPORTS = Path("reports")
REPORTS.mkdir(exist_ok=True)


def es_borough_stats() -> pd.DataFrame:
    """Return borough statistics from Elasticsearch."""
    aggs = {
        "by_borough": {
            "terms": {"field": "pickup_borough", "size": 20},
            "aggs": {
                "avg_fare": {"avg": {"field": "fare"}},
                "avg_distance": {"avg": {"field": "distance"}},
            },
        }
    }
    resp = es.search(index="taxi-trips", size=0, aggs=aggs)
    rows = []
    for bucket in resp["aggregations"]["by_borough"]["buckets"]:
        rows.append({
            "pickup_borough": bucket["key"],
            "trips": bucket["doc_count"],
            "avg_fare": bucket["avg_fare"]["value"],
            "avg_distance": bucket["avg_distance"]["value"],
        })
    return pd.DataFrame(rows).set_index("pickup_borough").sort_index()


def pandas_borough_stats() -> pd.DataFrame:
    """Same statistics computed independently from the cleaned CSV."""
    df = pd.read_csv("data/taxis_clean.csv")
    stats = df.groupby("pickup_borough").agg(
        trips=("trip_id", "count"),
        avg_fare=("fare", "mean"),
        avg_distance=("distance", "mean"),
    )
    return stats.sort_index()


def airport_trips() -> pd.DataFrame:
    """Pull every airport pickup using the scroll helper."""
    body = {
        "query": {"match": {"pickup_zone.text": "airport"}},
        "_source": [
            "trip_id", "pickup", "pickup_zone", "dropoff_borough",
            "distance", "fare", "tip_pct", "duration_min",
        ],
    }
    docs = [
        hit["_source"]
        for hit in helpers.scan(es, index="taxi-trips", query=body, size=1000)
    ]
    return pd.DataFrame(docs).sort_values("trip_id")


def main() -> int:
    info = es.info()
    print(
        f"Connected to {info['cluster_name']} "
        f"(Elasticsearch {info['version']['number']})"
    )

    es_df = es_borough_stats()
    pd_df = pandas_borough_stats()
    cmp = es_df.join(pd_df, how="outer", lsuffix="_es", rsuffix="_pd")
    pd.set_option("display.width", 140)

    print("\nBorough comparison (Elasticsearch vs pandas):")
    print(cmp.round(3).to_string())

    counts_ok = bool((cmp["trips_es"] == cmp["trips_pd"]).all())
    fare_diff = float((cmp["avg_fare_es"] - cmp["avg_fare_pd"]).abs().max())
    dist_diff = float(
        (cmp["avg_distance_es"] - cmp["avg_distance_pd"]).abs().max()
    )
    cmp.round(4).to_csv(REPORTS / "borough_report.csv")

    air = airport_trips()
    air.to_csv(REPORTS / "airport_trips.csv", index=False)
    print(
        f"\nAirport pickups exported: {len(air)} rows "
        f"-> {REPORTS / 'airport_trips.csv'}"
    )

    if counts_ok and fare_diff < 0.01 and dist_diff < 0.01:
        print(
            f"CROSS-CHECK PASSED: {len(cmp)} boroughs, counts identical, "
            f"max avg_fare diff {fare_diff:.4f}, "
            f"max avg_distance diff {dist_diff:.4f}"
        )
        return 0

    print(
        f"CROSS-CHECK FAILED: counts_ok={counts_ok}, "
        f"fare_diff={fare_diff}, dist_diff={dist_diff}"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
