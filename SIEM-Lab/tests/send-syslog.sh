#!/usr/bin/env bash
set -euo pipefail

DEV="${1:?device name required}"
COUNT="${2:-5}"
HOST_IP="$(ip -4 -o addr show docker0 | awk '{split($4,a,"/"); print a[1]}')"

[ -n "$HOST_IP" ] || { echo "Docker bridge IP not found"; exit 1; }

for i in $(seq 1 "$COUNT"); do
    case "$DEV" in
        fw-edge-01)
            MSG="%ASA-6-302013: Built inbound TCP connection 100${i} for outside:203.0.113.${i}/5432${i} to inside:10.10.0.5/443"
            ;;
        sw-core-01)
            MSG="%LINK-3-UPDOWN: Interface GigabitEthernet0/${i}, changed state to up"
            ;;
        *)
            MSG="generic syslog test message ${i}"
            ;;
    esac

    sudo docker run --rm --hostname "$DEV" busybox:1.36 \
      sh -c 'printf "<134>%s %s netdev: %s\n" "$(date "+%b %e %T")" "$2" "$3" | nc -u -w 1 "$1" 514' \
      sh "$HOST_IP" "$DEV" "$MSG"
done

echo "sent ${COUNT} messages as ${DEV} to ${HOST_IP}:514"
