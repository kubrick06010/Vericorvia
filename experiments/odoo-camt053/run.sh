#!/usr/bin/env bash
# Rebuilds the inputs, runs Odoo in Docker and refreshes results/.
set -euo pipefail
cd "$(dirname "$0")"
trap 'docker compose down --volumes >/dev/null 2>&1' EXIT
python3 make_inputs.py
docker compose build --quiet odoo
partial=$(mktemp)
docker compose run --rm -T odoo > "$partial"
python3 -m json.tool "$partial" > results/observations.json
rm -f "$partial"
python3 evaluate.py
