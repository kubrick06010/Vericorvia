# Runs inside `odoo shell`, which provides `env`. Prints observations as JSON.
# It records what Odoo stored and did; evaluate.py does the interpretation.
import base64
import json
from pathlib import Path

from odoo.modules.module import get_manifest
from odoo.release import version as odoo_version
from odoo.tools import html2plaintext

BASE = Path("/experiment")
CONFIG = json.loads((BASE / "scenarios.json").read_text())
MODULES = ("account_statement_import_camt", "account_statement_import_file", "account_reconcile_oca", "account_reconcile_model_oca")
# "default" keeps the chart's own rules. "all_text" also searches the notes and
# the reference, the most favourable text matching these rules offer.
RULE_SETS = {
    "default": {},
    "all_text": {
        "match_text_location_label": True,
        "match_text_location_note": True,
        "match_text_location_reference": True,
    },
}


class Rollback(Exception):
    pass


def money(value):
    return f"{abs(value):.2f}"


def allocations(invoices, moves):
    """Amounts of each invoice that Odoo settled with the given bank moves."""
    return [
        {"invoice": invoice.name, "amount": money(partial.amount)}
        for invoice in invoices
        for partial in invoice.line_ids.matched_credit_ids
        if partial.credit_move_id.move_id in moves
    ]


def prepare():
    company = env.company
    env["account.chart.template"].try_loading("es_pymes", company, install_demo=False)
    assert company.currency_id.name == "EUR", company.currency_id.name
    journal = env["account.journal"].search([("type", "=", "bank"), ("company_id", "=", company.id)], limit=1)
    journal.bank_account_id = env["res.partner.bank"].create(
        {"acc_number": CONFIG["company_iban"], "partner_id": company.partner_id.id}
    )
    customer = env["res.partner"].create({"name": CONFIG["customer"]["name"], "is_company": True})
    env["res.partner.bank"].create({"acc_number": CONFIG["customer"]["iban"], "partner_id": customer.id})
    invoices = env["account.move"]
    for item in CONFIG["invoices"]:
        invoice = env["account.move"].create({
            "move_type": "out_invoice",
            "partner_id": customer.id,
            "invoice_date": item["date"],
            "invoice_date_due": item["date"],
            "invoice_line_ids": [(0, 0, {"name": "Synthetic item", "quantity": 1, "price_unit": float(item["amount"]), "tax_ids": [(5,)]})],
        })
        invoice.action_post()
        assert invoice.name == item["number"], invoice.name
        assert money(invoice.amount_residual) == item["amount"], invoice.amount_residual
        invoices |= invoice
    return invoices


def observe(path, rules, invoices):
    models = env["account.reconcile.model"].search([("rule_type", "=", "invoice_matching")])
    # The default 18-month limit is relative to today and would make results drift.
    models.write({"past_months_limit": 0, **rules})
    data = path.read_bytes()
    wizard = env["account.statement.import"].create(
        {"statement_file": base64.b64encode(data), "statement_filename": path.name}
    )
    statements = env["account.bank.statement"].browse(wizard._import_file()["statement_ids"])
    lines = statements.line_ids
    result = {
        "lines": [
            {
                "amount": money(line.amount),
                "label": line.payment_ref or "",
                "reference": line.ref or "",
                "note": html2plaintext(line.narration or ""),
                "partner_found": bool(line._retrieve_partner()),
                "reconciled": line.is_reconciled,
            }
            for line in lines
        ],
        "source_file_attached": any(attachment.raw == data for attachment in statements.attachment_ids),
        "automatic": allocations(invoices, lines.move_id),
    }
    # What a user gets by validating the screen without changing anything.
    proposed = False
    for line in lines.filtered(lambda item: not item.is_reconciled):
        info = line.reconcile_data_info or {}
        if any(entry.get("counterpart_line_ids") for entry in info.get("data", [])) and info.get("can_reconcile"):
            proposed = True
            line.reconcile_bank_line()
    result["proposal_offered"] = proposed
    result["after_accepting_proposal"] = allocations(invoices, lines.move_id) if proposed else []
    # Whatever is neither the bank account nor an invoice settlement.
    bank = lines.journal_id.default_account_id
    remainder = lines.move_id.line_ids.filtered(lambda item: item.account_id != bank and not item.matched_debit_ids)
    result["unallocated"] = [
        {"account_type": item.account_id.account_type, "balance": f"{item.balance:.2f}"} for item in remainder
    ]
    return result


invoices = prepare()
observations = []
for rule_set, rules in RULE_SETS.items():
    for folder in sorted((BASE / "inputs").glob("camt.053.*")):
        for scenario in CONFIG["scenarios"]:
            result = {}
            try:
                # Every run starts from the same open invoices.
                with env.cr.savepoint():
                    result = observe(folder / f"{scenario['id']}.xml", rules, invoices)
                    raise Rollback
            except Rollback:
                pass
            env.invalidate_all()
            env.registry.clear_all_caches()
            observations.append({"scenario": scenario["id"], "message": folder.name, "rules": rule_set, **result})

print(json.dumps({
    "odoo_version": odoo_version,
    "modules": {name: get_manifest(name)["version"] for name in MODULES},
    "observations": observations,
}))
