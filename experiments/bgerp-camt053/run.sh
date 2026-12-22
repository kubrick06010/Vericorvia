#!/usr/bin/env bash
# Runs the bgERP importer in Docker on the statements of the Odoo experiment and refreshes results/.
set -euo pipefail
cd "$(dirname "$0")"
source=../odoo-camt053
python3 "$source/make_inputs.py"
docker build --quiet --tag vericorvia-bgerp-camt053 . >/dev/null
partial=$(mktemp)
trap 'rm -f "$partial"' EXIT
docker run --rm --network none \
  -v "$PWD/bgerp_probe.php:/experiment/bgerp_probe.php:ro" \
  -v "$PWD/$source/scenarios.json:/experiment/scenarios.json:ro" \
  -v "$PWD/$source/inputs:/experiment/inputs:ro" \
  vericorvia-bgerp-camt053 > "$partial"
python3 -m json.tool "$partial" > results/observations.json
python3 summarise_import.py
