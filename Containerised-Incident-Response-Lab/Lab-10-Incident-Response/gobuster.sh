#!/usr/bin/env bash
docker run --rm --network irlab_labnet \
  -v "$HOME/irlab":/data gobuster:v3.6 "$@"
