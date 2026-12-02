#!/usr/bin/env python3
import os
import json
from elasticsearch import Elasticsearch

es = Elasticsearch(
    "http://localhost:9200",
    basic_auth=("elastic", os.environ["ELASTIC_PASSWORD"]),
)

INDEX = "ssh-auth-2024.05"

# Existing brute-force detection
agg = {
    "size": 0,
    "aggs": {
        "by_ip": {
            "terms": {"field": "source.ip", "size": 50},
            "aggs": {
                "fails": {"filter": {"term": {"event.outcome": "failure"}}},
                "success": {"filter": {"term": {"event.outcome": "success"}}}
            }
        }
    }
}

resp = es.search(index=INDEX, body=agg)
alerts = 0

for bucket in resp["aggregations"]["by_ip"]["buckets"]:
    ip = bucket["key"]
    fails = bucket["fails"]["doc_count"]
    success = bucket["success"]["doc_count"]

    if fails > 20 and success >= 1:
        print(f"ALERT: brute-force compromise from {ip} ({fails} fails, {success} success)")
        alerts += 1

print(f"Brute-force hunt complete: {alerts} alert(s)")

# Cross-index SSH-to-process correlation
with open("challenge-eql.json") as f:
    eql_query = json.load(f)["query"]

eql_result = es.eql.search(
    index="ssh-auth-2024.05,auditd-2024.05",
    query=eql_query,
)

sequences = eql_result["hits"]["sequences"]

for sequence in sequences:
    events = sequence["events"]
    ssh_event = events[0]["_source"]
    process_event = events[1]["_source"]

    print(
        "ALERT: SSH root login followed by suspicious execution "
        f"on {ssh_event['host']['name']}: "
        f"{process_event['process']['name']} "
        f"at {process_event['@timestamp']}"
    )

print(f"Cross-index hunt complete: {len(sequences)} sequence(s)")
