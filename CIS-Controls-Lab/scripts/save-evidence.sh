#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -lt 2 ]; then
    echo "Usage: save-evidence.sh filename command [args...]"
    exit 1
fi

filename="$1"
shift

mkdir -p "$HOME/cis-lab/evidence"
"$@" 2>&1 | tee "$HOME/cis-lab/evidence/$filename"
