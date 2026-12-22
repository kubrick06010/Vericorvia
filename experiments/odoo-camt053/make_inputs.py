#!/usr/bin/env python3
"""Generate the synthetic camt.053 statements from scenarios.json."""

from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
VERSIONS = ("02", "08")


def add(parent: ET.Element, path: str, text: str | None = None, **attributes: str) -> ET.Element:
    """Append nested elements given as a/b/c and return the last one."""
    for tag in path.split("/"):
        parent = ET.SubElement(parent, tag)
    parent.text = text
    parent.attrib.update(attributes)
    return parent


def remittance(details: ET.Element, scenario: dict) -> None:
    node = add(details, "RmtInf")
    kind = scenario["remittance"]
    if kind == "unstructured":
        add(node, "Ustrd", " ".join(scenario["allocations"]))
        return
    for number, amount in scenario["allocations"].items():
        block = add(node, "Strd")
        if kind == "referred_document":
            document = add(block, "RfrdDocInf")
            add(document, "Tp/CdOrPrtry/Cd", "CINV")
            add(document, "Nb", number)
        add(block, "RfrdDocAmt/RmtdAmt", amount, Ccy="EUR")
        if kind == "creditor_reference":
            reference = add(block, "CdtrRefInf")
            add(reference, "Tp/CdOrPrtry/Cd", "SCOR")
            add(reference, "Ref", number)


def build(scenario: dict, config: dict, version: str) -> bytes:
    total = str(sum(Decimal(value) for value in scenario["allocations"].values()))
    root = ET.Element("Document", xmlns=f"urn:iso:std:iso:20022:tech:xsd:camt.053.001.{version}")
    message = add(root, "BkToCstmrStmt")
    header = add(message, "GrpHdr")
    add(header, "MsgId", f"MSG-{scenario['id']}"[:35])
    add(header, "CreDtTm", "2026-02-02T08:00:00")
    statement = add(message, "Stmt")
    add(statement, "Id", f"STMT-{scenario['id']}"[:35])
    add(statement, "CreDtTm", "2026-02-02T08:00:00")
    account = add(statement, "Acct")
    add(account, "Id/IBAN", config["company_iban"])
    add(account, "Ccy", "EUR")
    for code, amount in (("OPBD", "0.00"), ("CLBD", total)):
        balance = add(statement, "Bal")
        add(balance, "Tp/CdOrPrtry/Cd", code)
        add(balance, "Amt", amount, Ccy="EUR")
        add(balance, "CdtDbtInd", "CRDT")
        add(balance, "Dt/Dt", "2026-02-01")
    entry = add(statement, "Ntry")
    add(entry, "Amt", total, Ccy="EUR")
    add(entry, "CdtDbtInd", "CRDT")
    add(entry, "Sts" if version == "02" else "Sts/Cd", "BOOK")
    add(entry, "BookgDt/Dt", "2026-02-01")
    add(entry, "ValDt/Dt", "2026-02-01")
    code = add(entry, "BkTxCd/Domn")
    add(code, "Cd", "PMNT")
    family = add(code, "Fmly")
    add(family, "Cd", "RCDT")
    add(family, "SubFmlyCd", "ESCT")
    details = add(entry, "NtryDtls/TxDtls")
    add(details, "Refs/EndToEndId", "E2E-0001")
    if version == "02":
        add(details, "AmtDtls/TxAmt/Amt", total, Ccy="EUR")
    else:
        add(details, "Amt", total, Ccy="EUR")
        add(details, "CdtDbtInd", "CRDT")
    parties = add(details, "RltdPties")
    add(parties, "Dbtr/Nm" if version == "02" else "Dbtr/Pty/Nm", config["customer"]["name"])
    add(parties, "DbtrAcct/Id/IBAN", config["customer"]["iban"])
    remittance(details, scenario)
    ET.indent(root)
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def main() -> None:
    config = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    for version in VERSIONS:
        folder = HERE / "inputs" / f"camt.053.001.{version}"
        folder.mkdir(parents=True, exist_ok=True)
        for scenario in config["scenarios"]:
            (folder / f"{scenario['id']}.xml").write_bytes(build(scenario, config, version))


if __name__ == "__main__":
    main()
