# Versions are pinned so that a result refers to exact code.
FROM odoo:18.0@sha256:e8a19805ceb349f5b0755516a49adb367b95e40be1f479dd49a5c431c632a2aa

# OCA modules (AGPL-3/LGPL-3) are fetched at build time, not redistributed here.
ADD https://github.com/OCA/bank-statement-import.git#6a744df1bda045800747bfc78c1610306be9ea2b /opt/oca/bank-statement-import
ADD https://github.com/OCA/account-reconcile.git#19c995ed6d91bc7ad495efb39c01276340213bb5 /opt/oca/account-reconcile

COPY scenarios.json odoo_probe.py /experiment/
COPY inputs /experiment/inputs
COPY entrypoint.sh /experiment/entrypoint.sh
ENTRYPOINT ["bash", "/experiment/entrypoint.sh"]
