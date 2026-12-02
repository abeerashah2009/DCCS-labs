#!/bin/bash
set -a
source .env
set +a

curl -sS -u "elastic:${ELASTIC_PASSWORD}" -X POST \
  "http://localhost:5601/api/detection_engine/rules" \
  -H 'kbn-xsrf: true' \
  -H 'Content-Type: application/json' -d '{
    "rule_id": "lab-sudoers-change",
    "name": "Modification of sudoers.d Files (Lab)",
    "description": "Detects auditd records containing the sudoers_change key.",
    "risk_score": 47,
    "severity": "medium",
    "type": "query",
    "language": "kuery",
    "index": ["soc-logs-*"],
    "query": "event.module : \"auditd\" and event.original : \"*sudoers_change*\"",
    "interval": "5m",
    "from": "now-6h",
    "enabled": true,
    "tags": ["lab","privilege-escalation"]
  }' | jq '{id:.id, rule_id:.rule_id, enabled:.enabled, errors:.error, message:.message}'
