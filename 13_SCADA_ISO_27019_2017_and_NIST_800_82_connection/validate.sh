#!/usr/bin/env bash
set -uo pipefail
P(){ echo "PASS - $1"; }
F(){ echo "FAIL - $1"; FAILED=1; }
FAILED=0
cd ~/scada-lab

docker ps --filter name=plc --format '{{.Status}}' | grep -q Up && P "T1 PLC running" || F "T1 PLC running"
docker ps --filter name=conpot --format '{{.Status}}' | grep -q Up && P "T2 Conpot running" || F "T2 Conpot running"
[ "$(docker logs conpot 2>&1 | grep -ci modbus)" -ge 1 ] && P "T2 Conpot modbus" || F "T2 Conpot modbus"
[ "$(jq '[.assets[]|select(.modbus_tcp_open==true)]|length' inventory/discovered.json)" = "2" ] && P "T3 discovery inventory" || F "T3 discovery inventory"

if [ -f pcaps/attack.pcap ]; then
  bash detect/detect_writes.sh pcaps/attack.pcap 30 >/dev/null 2>&1 || true
  ALERT_OUTPUT=$(bash detect/detect_writes.sh pcaps/attack.pcap 30 2>&1 || true)
  echo "$ALERT_OUTPUT" | grep -q ALERT && P "T5 detection alerts" || F "T5 detection alerts"
else
  F "T5 pcap missing"
fi

docker exec hmi python -c "from pymodbus.client import ModbusTcpClient as C;c=C('172.30.0.10',port=502,timeout=3);print(c.connect());c.close()" 2>/dev/null | grep -q True && P "T6 authorised HMI reaches PLC" || F "T6 authorised HMI reaches PLC"

if timeout 5 python venv/bin/python hmi/hmi_poll.py 127.0.0.1 502 2>/dev/null | grep -q coils; then
  F "T6 host still reaches 502"
else
  P "T6 host cannot reach 502"
fi

if [ -x policy/opa ]; then
  CLEAN=$(policy/opa eval -i inventory/controls.json -d policy/scada.rego 'data.scada.deny' --format raw 2>/dev/null)
  [ "$CLEAN" = "[]" ] && P "T7 OPA clean inventory compliant" || F "T7 OPA clean inventory compliant"
  jq 'del(.controls[0].nist_800_82)' inventory/controls.json > /tmp/bad.json
  BAD=$(policy/opa eval -i /tmp/bad.json -d policy/scada.rego 'data.scada.deny' --format raw 2>/dev/null)
  [ "$BAD" != "[]" ] && P "T7 OPA catches violation" || F "T7 OPA catches violation"
else
  F "T7 opa binary missing"
fi

echo "-----"
[ "$FAILED" = "0" ] && echo "ALL CHECKS PASSED" || echo "SOME CHECKS FAILED"
