#!/usr/bin/env bash
# Creates a throwaway database, runs the probe and prints JSON on stdout.
set -euo pipefail
options=(
  --database=experiment --db_host=db --db_user=odoo --db_password=odoo
  --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/opt/oca/bank-statement-import,/opt/oca/account-reconcile
  --log-level=warn --no-http
)
odoo "${options[@]}" --without-demo=all --stop-after-init \
  --init=l10n_es,account_statement_import_camt,account_reconcile_oca >&2
odoo shell "${options[@]}" < /experiment/odoo_probe.py
