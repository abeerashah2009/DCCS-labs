#!/usr/bin/env bash
ES="http://localhost:9200"
AUTH="elastic:${ELASTIC_PASSWORD}"
pass=0
fail=0

chk(){
  if eval "$2"; then
    echo "PASS - $1"
    pass=$((pass+1))
  else
    echo "FAIL - $1"
    fail=$((fail+1))
  fi
}

chk "ES cluster reachable & green/yellow" \
  'curl -sS --noproxy "*" -u "$AUTH" "$ES/_cluster/health" | jq -e ".status==\"green\" or .status==\"yellow\"" >/dev/null'

chk "ingest pipeline ssh-auth exists" \
  'curl -sS --noproxy "*" -u "$AUTH" "$ES/_ingest/pipeline/ssh-auth" | jq -e ".[\"ssh-auth\"]" >/dev/null'

chk "index has 85 docs" \
  '[ "$(curl -sS --noproxy "*" -u "$AUTH" "$ES/ssh-auth-2024.05/_count" | jq .count)" = "85" ]'

chk "60 failures + 25 successes parsed" \
  'curl -sS --noproxy "*" -u "$AUTH" "$ES/ssh-auth-2024.05/_search?size=0" -H "Content-Type: application/json" -d "{\"aggs\":{\"o\":{\"terms\":{\"field\":\"event.outcome\"}}}}" | jq -e "([.aggregations.o.buckets[]|select(.key==\"failure\").doc_count]|add==60) and ([.aggregations.o.buckets[]|select(.key==\"success\").doc_count]|add==25)" >/dev/null'

chk "brute-force source identified" \
  'curl -sS --noproxy "*" -u "$AUTH" "$ES/ssh-auth-2024.05/_search?size=0" -H "Content-Type: application/json" -d "{\"query\":{\"term\":{\"event.outcome\":\"failure\"}},\"aggs\":{\"ip\":{\"terms\":{\"field\":\"source.ip\",\"size\":1}}}}" | jq -e ".aggregations.ip.buckets[0].key==\"203.0.113.47\"" >/dev/null'

chk "EQL failure->success sequence found" \
  'curl -sS --noproxy "*" -u "$AUTH" "$ES/ssh-auth-2024.05/_eql/search" -H "Content-Type: application/json" -d "{\"query\":\"sequence by source.ip with maxspan=10m [ authentication where event.outcome == \\\"failure\\\" ] [ authentication where event.outcome == \\\"success\\\" ]\"}" | jq -e ".hits.sequences|length>=1" >/dev/null'

chk "EQL lateral movement web01->other host found" \
  'curl -sS --noproxy "*" -u "$AUTH" "$ES/ssh-auth-2024.05/_eql/search" -H "Content-Type: application/json" -d "{\"query\":\"sequence by user.name with maxspan=2m [ authentication where event.outcome == \\\"success\\\" and host.name == \\\"web01\\\" ] [ authentication where event.outcome == \\\"success\\\" and host.name != \\\"web01\\\" ]\"}" | jq -e ".hits.sequences|length>=1" >/dev/null'

echo "-------------------------------"
echo "PASSED: $pass  FAILED: $fail"
[ "$fail" -eq 0 ]
