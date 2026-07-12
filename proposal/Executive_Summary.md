# Vericorvia

**European Commercial–Financial Traceability Initiative**

## Executive summary for institutional consultation

**Version:** 0.1.0-policy-research

Europe already has strong systems for electronic invoices, VAT reporting, payments, digital identity and accounting. The open question is whether the relationships among those systems remain usable from beginning to end.

A payment can reach the correct account while the supplier still has to identify manually which invoices it settles. A consumer can show a bank payment but not the item purchased. An auditor can find the order, invoice and payment, but only by navigating several systems and local conventions.

The problem is not simply a lack of references. EN 16931, Peppol, ISO 20022 and SEPA already define many. SEPA rules protect ordinary remittance information during transport. Mainstream ERP systems already import bank statements and reconcile payments.

The possible weakness is at the boundaries between systems: structured data may become flattened text, repeated references may be lost, complex allocations may depend on optional bank services, and relationships stored inside one ERP may not be portable.

The most important cases to test are:

- one payment settling many invoices;
- one invoice paid in instalments;
- deductions, disputes and residual balances;
- credit notes, returns and refunds;
- factoring and changed payees;
- fees and currency differences;
- consumer proof of purchase;
- migration between banks, ERP systems or providers.

Vericorvia recommends a 12–18 month European research and pilot programme—not a new technical mandate.

The programme should:

1. map current standards and implementations;
2. trace controlled transactions through invoice, bank and ERP systems;
3. measure actual manual work and integration costs;
4. test consumer, SME, banking and audit cases;
5. protect privacy through data minimisation and distributed storage;
6. publish open test fixtures and results;
7. decide formally whether any intervention is needed.

The final decision should choose the least expansive effective option:

1. no action;
2. implementation guidance;
3. conformance tools and mappings;
4. an extension or profile within existing standards;
5. only as a last resort, a narrowly scoped new framework.

Vericorvia must not become a central database of European purchases and payments. Transaction content should remain with organisations that already have a lawful reason to hold it. Consumers should not have to disclose complete bank histories, and tax data should not be reused for unrelated commercial profiling.

Success does not require creating a standard. A reliable finding that existing mechanisms are sufficient would also be a successful outcome.

The full consultation draft is available in `proposal/Proposal_to_European_Commission.md`; the technical evidence is maintained in `whitepaper/WhitePaper.md` and `research/`.
