#!/bin/sh
# Use an empty container filesystem for the database and read-only recovery sources.
set -eu
source_dir=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
docker run --rm --network none --cap-drop ALL \
  --security-opt no-new-privileges \
  -e N8N_DIAGNOSTICS_ENABLED=false \
  -e N8N_VERSION_NOTIFICATIONS_ENABLED=false \
  --mount "type=bind,src=$source_dir,dst=/recovery,readonly" \
  --entrypoint /bin/sh n8nio/n8n:2.49.7@sha256:17a3e5a8c5e2a7440cc757f5392d57b50eefdfd46eac4532a7dea9bf2735d9ae -ec '
    test "$(n8n --version)" = "2.49.7"
    n8n import:workflow --separate --input=/recovery/workflows/
    n8n export:workflow --all --output=/tmp/restored.json
    node /recovery/verify.mjs /tmp/restored.json
  '
