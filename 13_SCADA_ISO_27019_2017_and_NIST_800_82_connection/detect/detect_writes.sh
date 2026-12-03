#!/usr/bin/env bash
set -uo pipefail

PCAP="${1:?usage: detect_writes.sh <pcap> <threshold>}"
THRESHOLD="${2:?usage: detect_writes.sh <pcap> <threshold>}"

COUNT=$(tshark -r "$PCAP" -d tcp.port==502,mbtcp \
  -T fields -e modbus.func_code 2>/dev/null |
  awk '$1==5 || $1==6 || $1==15 || $1==16 {n++} END {print n+0}')

if [ "$COUNT" -gt "$THRESHOLD" ]; then
  echo "ALERT modbus write flood COUNT=$COUNT"
  exit 1
else
  echo "OK modbus write COUNT=$COUNT"
  exit 0
fi
