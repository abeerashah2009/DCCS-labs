#!/usr/bin/env bash
# Simulate SSH brute-force activity for SIEM detection testing.
set -euo pipefail

ATTACKER="198.51.100.66"
PORT="${1:-22}"

# Generate genuine failed SSH authentication attempts.
for u in root admin test oracle postgres backup guest ubuntu deploy svc; do
  ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=3 \
      -o PreferredAuthentications=password -o PubkeyAuthentication=no \
      -p "$PORT" "${u}@127.0.0.1" exit 2>/dev/null || true
done

# Generate 25 controlled attacker-attributed test events.
for p in $(seq 40001 40025); do
  logger -p authpriv.info -t sshd \
    "Failed password for invalid user admin from ${ATTACKER} port ${p} ssh2"
done

echo "brute force burst complete from ${ATTACKER}"
