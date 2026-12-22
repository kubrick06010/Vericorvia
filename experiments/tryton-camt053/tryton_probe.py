"""Runs inside the container. Prints what Tryton stored and did as JSON.

It only records; summarise.py does the interpretation.
"""
import datetime as dt
import json
import os
import sys
import traceback
from decimal import Decimal
from importlib.metadata import version
from pathlib import Path

from proteus import Model, Wizard
from trytond.modules.account.tests.tools import create_chart, create_fiscalyear, get_accounts
from trytond.modules.account_invoice.tests.tools import set_fiscalyear_invoice_sequences
from trytond.modules.company.tests.tools import create_company
from trytond.modules.currency.tests.tools import get_currency
from trytond.tests.tools import activate_modules

BASE = Path("/experiment")
CONFIG = json.loads((BASE / "scenarios.json").read_text())
MODULES = ("trytond", "trytond-account-statement", "trytond-account-statement-sepa", "trytond-account-statement-rule")
# Tryton has no predefined rules. A rule can name one invoice only, so these are
# the two ways to look for its number in the remittance text.
NUMBER = r"(?P<invoice>INV/\d{4}/\d{5})"
RULE_SETS = {"none": None, "whole_text": f"^{NUMBER}$", "first_number": NUMBER}


def money(value):
    return f"{value:.2f}"


def prepare():
    activate_modules(
        ["account_statement_sepa", "account_statement_rule"],
        lambda config: create_company(currency=get_currency("EUR", config=config), config=config),
        create_chart,
    )
    fiscalyear = set_fiscalyear_invoice_sequences(create_fiscalyear(today=dt.date(2026, 6, 1)))
    fiscalyear.click("create_period")
    Sequence = Model.get("ir.sequence.strict")
    # Same invoice numbers as in the Odoo experiment, so the same files apply.
    sequence = Sequence(fiscalyear.invoice_sequences[0].out_invoice_sequence.id)
    sequence.prefix, sequence.padding = "INV/2026/", 5
    sequence.save()

    accounts = get_accounts()
    Party, Bank, BankAccount = Model.get("party.party"), Model.get("bank"), Model.get("bank.account")
    Company = Model.get("company.company")
    company, = Company.find()
    customer = Party(name=CONFIG["customer"]["name"])
    customer.save()
    bank_party = Party(name="Synthetic Bank")
    bank_party.save()
    bank = Bank(party=bank_party)
    bank.save()
    bank_accounts = []
    for owner, iban in ((company.party, CONFIG["company_iban"]), (customer, CONFIG["customer"]["iban"])):
        account = BankAccount(bank=bank)
        account.owners.append(Party(owner.id))
        number = account.numbers.new()
        number.type, number.number = "iban", iban
        account.save()
        bank_accounts.append(account)

    account_journal, = Model.get("account.journal").find([("code", "=", "STA")], limit=1)
    Model.get("account.statement.journal")(
        name="Bank", journal=account_journal, account=accounts["cash"],
        bank_account=bank_accounts[0], validation="balance",
    ).save()

    invoices = []
    for item in CONFIG["invoices"]:
        invoice = Model.get("account.invoice")(type="out", party=customer)
        invoice.invoice_date = dt.date.fromisoformat(item["date"])
        line = invoice.lines.new()
        line.description, line.quantity = "Synthetic item", 1
        line.unit_price, line.account = Decimal(item["amount"]), accounts["revenue"]
        invoice.click("post")
        assert invoice.number == item["number"], invoice.number
        assert money(invoice.amount_to_pay) == item["amount"], invoice.amount_to_pay
        invoices.append(invoice.id)
    return invoices


def settle(statement, invoices):
    """Post the statement and report what it did to each invoice."""
    Invoice = Model.get("account.invoice")
    drafted = [
        {"invoice": line.related_to.number if line.related_to else None, "amount": money(line.amount)}
        for line in statement.lines
    ]
    error = None
    try:
        statement.click("validate_statement")
        statement.click("post")
    except Exception as exception:  # The message is the observation.
        error = f"{type(exception).__name__}: {exception}"
    posted = error is None
    return {
        "drafted": drafted,
        "posted": posted,
        "refused_because": error,
        "open_amounts": {i.number: money(i.amount_to_pay) for i in map(Invoice, invoices)} if posted else None,
        "states": {i.number: i.state for i in map(Invoice, invoices)} if posted else None,
    }


def import_statement(path):
    wizard = Wizard("account.statement.import")
    wizard.form.file_ = path.read_bytes()
    wizard.form.file_name = path.name
    wizard.form.file_format = "camt_053_001"
    wizard.execute("import_")
    statement, = Model.get("account.statement").find()
    return statement


def observe(path, scenario, rule_set, invoices):
    if pattern := RULE_SETS.get(rule_set):
        key, = Model.get("account.statement.origin.information").find([("name", "=", "camt_remittance_information")])
        rule = Model.get("account.statement.rule")(name=rule_set)
        information = rule.information_rules.new()
        information.key, information.char = key, pattern
        rule.lines.new().amount = "pending"
        rule.save()
    statement = import_statement(path)
    result = {
        "lines": [
            {
                "amount": money(origin.amount),
                "label": origin.description or "",
                "reference": origin.number or "",
                "note": "\n".join(f"{key}: {value}" for key, value in sorted((origin.information or {}).items())),
                "partner_found": bool(origin.party),
            }
            for origin in statement.origins
        ],
        "source_file_attached": bytes(statement.origin_file or b"") == path.read_bytes(),
    }
    if rule_set == "manual":
        # A user who already knows the invoices selects them in the stated order
        # and keeps the amounts that Tryton fills in.
        Invoice = Model.get("account.invoice")
        origin, = statement.origins
        for number in scenario["allocations"]:
            invoice, = Invoice.find([("number", "=", number)])
            origin.lines.new().related_to = invoice
        statement.save()
    else:
        statement.click("apply_rules")
    statement.reload()
    return {**result, **settle(statement, invoices)}


def isolated(function, *arguments):
    """Run in a forked copy, so every case starts from the same open invoices."""
    reader, writer = os.pipe()
    if (pid := os.fork()) == 0:
        status = 1
        try:
            os.close(reader)
            with os.fdopen(writer, "w") as stream:
                json.dump(function(*arguments), stream)
            status = 0
        except BaseException:
            traceback.print_exc()
        finally:
            sys.stderr.flush()
            os._exit(status)
    os.close(writer)
    with os.fdopen(reader) as stream:
        data = stream.read()
    if os.waitpid(pid, 0)[1]:
        raise RuntimeError(f"failed: {arguments}")
    return json.loads(data)


def main():
    invoices = prepare()
    observations = []
    for rule_set in (*RULE_SETS, "manual"):
        for folder in sorted((BASE / "inputs").glob("camt.053.*")):
            for scenario in CONFIG["scenarios"]:
                path = folder / f"{scenario['id']}.xml"
                observations.append({
                    "scenario": scenario["id"], "message": folder.name, "rules": rule_set,
                    **isolated(observe, path, scenario, rule_set, invoices),
                })
    print(json.dumps({"modules": {name: version(name) for name in MODULES}, "observations": observations}))


if __name__ == "__main__":
    main()
