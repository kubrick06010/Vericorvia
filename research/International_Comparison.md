# International Comparison

**Status:** source-backed landscape baseline

**As of:** 2026-07-12

## Research question

Do systems outside Europe already provide the commercial-to-financial traceability that Vericorvia is investigating, and what design or governance lessons can Europe reuse?

## Comparison method

Each jurisdiction is assessed across the same layers:

1. invoice semantics;
2. participant discovery and document transport;
3. tax reporting or fiscal authorisation;
4. payment and remittance linkage;
5. bank-to-customer return data;
6. ERP/accounting integration;
7. identity, integrity and status events;
8. persistence and access to evidence.

The comparison does not score central tax clearance, Peppol document exchange and voluntary market networks as equivalent. A strong fiscal system may still leave payment reconciliation outside scope; a strong exchange network may intentionally keep tax authorities out of the document flow.

## Summary matrix

| Jurisdiction | Primary model | Invoice exchange | Tax-authority role | Payment/remittance integration | Evidence relevant to Vericorvia | Current conclusion |
|---|---|---|---|---|---|---|
| Singapore | Nationwide Peppol-based InvoiceNow with phased GST data transmission | Structured B2B exchange through accredited providers and Peppol IDs | IRAS receives required invoice data from GST-registered businesses in phased rollout | Payment integration not established by the sources examined | Same network can support business exchange and tax submission, with grants/free SME solutions | Strong invoice/tax coordination; no proof yet of end-to-end bank/ERP evidence chain. |
| Australia | Peppol eInvoicing under ATO Peppol Authority | Four-corner exchange through accredited access points | ATO states it does not receive or view exchanged eInvoices in its Peppol Authority role | Not established by the sources examined | Clear separation between network governance and tax-data possession | Strong transport/interoperability reference; not a demonstrated payment traceability solution. |
| New Zealand | AU–NZ Peppol interoperability with NZBN participant identity | Peppol exchange using AU–NZ specifications; government adoption and prompt-payment rules | MBIE operates NZ Peppol Authority; examined sources do not establish invoice-copy collection for tax | Prompt-payment policy links operational outcome, not transaction-level payment semantics | NZBN is used as Peppol receiver ID; mutual AU/NZ provider recognition | Useful identity and cross-border-governance pattern; financial linkage remains unproven. |
| Brazil | State-linked fiscal-document ecosystem (NF-e/NFC-e/NFS-e/SPED) | Fiscal documents generated, validated, authorised/stored through public infrastructure depending on document type | Central or federated tax administrations are integral to fiscal document lifecycle | NF-e layouts include payment-related fields, but bank settlement propagation was not established in this pass | Strong identifiers, digital signatures, authorisation, event and distribution infrastructure | Strong fiscal traceability; must not be assumed to equal commercial-payment reconciliation. |
| United States | Market-led federated exchange framework overseen by DBNAlliance, developed with BPC/Federal Reserve collaboration | Service-provider exchange across heterogeneous platforms | No federal tax-clearance role in the examined framework | Separate e-remittance exchange pilot validated delivery; multiple payment rails remain possible | Explicit recognition that invoice exchange, remittance delivery and payment can be distinct but coordinated layers | Closest conceptual analogue to an interoperability layer; maturity/adoption and persistent linkage require further evidence. |

## Singapore

### Established

- IMDA operates Singapore's Peppol Authority and accredits access-point and InvoiceNow-ready solution providers.
- InvoiceNow is a nationwide structured e-invoicing network based on Peppol.
- GST-registered businesses are being phased into a requirement to transmit invoice data to IRAS using InvoiceNow-ready solutions, with the current schedule extending to April 2031.
- The requirement covers specified supply and purchase data and includes invoices, receipts, debit notes and credit notes in stated circumstances.
- Government support includes transition grants and free-of-charge solutions for eligible businesses.

### Boundary

The sources show coordinated invoice exchange and tax submission. They do not demonstrate that payment instruction, settlement, bank return and accounting clearing share a durable transaction relationship. InvoiceNow's naming similarity to PayNow is not evidence of technical payment linkage.

### Reusable lesson

A common delivery network, accredited intermediaries, directory identity and phased tax reporting can coexist. Vericorvia should test whether an extension/profile inside such infrastructure is sufficient before proposing another network.

Primary sources:

- [IMDA — Nationwide E-Invoicing Initiative](https://www.imda.gov.sg/how-we-can-help/nationwide-e-invoicing-framework)
- [IRAS — GST InvoiceNow Requirement](https://www.iras.gov.sg/taxes/goods-services-tax-%28gst%29/gst-invoicenow-requirement)

## Australia and New Zealand

### Established

- Australia adopted Peppol in 2019, with the ATO acting as Peppol Authority.
- The ATO states that it does not receive a copy of or view invoices exchanged through the network in that role.
- New Zealand uses the Peppol network and AU–NZ specification; an NZ receiver's Peppol ID is its New Zealand Business Number (NZBN).
- Australia and New Zealand recognise accredited providers through their linked authority arrangements.
- New Zealand public-sector rules effective in 2026 connect e-invoice receipt with prompt-payment targets, including a five-business-day target for mandated agencies under stated conditions.

### Boundary

Prompt payment is an outcome and governance commitment. It is not evidence that invoice references are carried through payment schemes and returned to suppliers' ERP systems. The deliberate ATO separation also illustrates that network metadata and tax access are policy choices, not inherent properties of Peppol.

### Reusable lesson

Use existing business identifiers and mutual provider accreditation where possible. Keep document transport, regulator access and payment evidence as separately governed capabilities.

Primary sources:

- [ATO — Peppol](https://www.ato.gov.au/businesses-and-organisations/einvoicing/peppol)
- [ATO Software Developers — eInvoicing](https://softwaredevelopers.ato.gov.au/eInvoicing)
- [New Zealand eInvoicing — Peppol directory and NZBN](https://www.einvoicing.govt.nz/peppol)
- [MBIE — 2026 eInvoicing and prompt-payment rules](https://www.mbie.govt.nz/about/news/government-einvoicing-and-prompt-payment-rules-take-effect-this-month)

## Brazil

### Established

- SPED is a public digital bookkeeping and fiscal-document ecosystem using digital certification to support legal validity.
- NF-e is a structured electronic fiscal document for goods, with a mature authorisation, event and document-distribution infrastructure.
- NFC-e, NFS-e and other document families address different transaction types and governmental competencies.
- The national NFS-e service describes generation, validation and electronic storage of service invoices and provides web, app and API routes.
- Official NF-e resources publish current schemas, technical notes, event mechanisms and payment-means tables.

### Boundary

Brazil demonstrates strong fiscal-document identity, authority validation and lifecycle events. The present evidence does not show that acquiring, PIX/bank settlement and ERP clearing preserve a universal typed link to every fiscal-document line or adjustment. Fiscal availability to government is also not a suitable default for European commercial traceability under GDPR and proportionality principles.

### Reusable lesson

Stable keys, signed/authorised documents, explicit event histories, distribution services and machine-readable schemas are valuable. Central fiscal collection should be evaluated separately from the minimum commercial linking layer.

Primary sources:

- [Brazil SPED portal](https://www.gov.br/sped/pt-br)
- [NF-e official portal — technical documents](https://www.nfe.fazenda.gov.br/PORTal/listaConteudo.aspx?tipoConteudo=04BIflQt1aY=)
- [National NFS-e FAQ](https://www.gov.br/nfse/pt-br/biblioteca/copy_of_perguntas-frequentes/copy_of_faq-nfs-e)
- [National NFS-e technical documentation](https://www.gov.br/nfse/pt-br/nfs-e-via/documentacao-tecnica)

## United States

### Established

- Federal Reserve and Business Payments Coalition work supported an e-invoice exchange framework designed for interoperable exchange across different business platforms.
- Pilot participants established DBNAlliance in 2023 to govern the market-ready framework.
- The architecture separates business endpoints from service-provider access points, discovery/governance and payload transformation.
- Federal Reserve/BPC work treats electronic remittance as a related but separable exchange problem.
- An e-remittance exchange pilot conducted from 2023 to 2024 validated that such a framework can exchange and automate remittance information.
- Payment may occur over ACH, wire, instant or card rails; remittance can travel with a payment where supported or through a parallel exchange when it is complex or voluminous.

### Boundary

The sources demonstrate framework design and successful pilots, not ubiquitous adoption or a single persistent transaction graph. Sending invoice and remittance through related exchange architectures does not itself prove settlement confirmation, line allocation and audit evidence remain linked in every endpoint system.

### Reusable lesson

Vericorvia may be more effective as a cross-network profile that defines typed links and conformance tests while allowing data to travel through the invoice network, payment message or a parallel remittance channel. This is a design hypothesis, not yet a recommendation.

Primary sources:

- [Federal Reserve — Electronic Invoices](https://fedpaymentsimprovement.org/strategic-initiatives/payments-efficiency/electronic-invoices/)
- [Federal Reserve — Electronic Remittance Information](https://fedpaymentsimprovement.org/strategic-initiatives/payments-efficiency/electronic-remittance-information/)
- [Federal Reserve — Exchange Framework explanation](https://fedpaymentsimprovement.org/news/blog/the-e-invoice-exchange-framework-paving-the-path-to-b2b-payments-modernization/)

## Cross-jurisdiction findings

### What already exists

- Federated document-exchange networks and access-point governance.
- Strong invoice/fiscal schemas and identifiers.
- Participant directories based on legal/business identifiers.
- Tax-reporting integration through the e-invoice ecosystem.
- Separate structured remittance exchange for cases where payment rails are insufficient.
- Public incentives, phased mandates and prompt-payment policies.

### What remains unproven across all four models

- A universally portable relationship covering order, fulfilment, invoice, tax event, payment, bank return, adjustment and ledger entry.
- Lossless propagation of one-to-many and many-to-one allocations into endpoint accounting systems.
- A consumer-accessible evidence model with selective disclosure.
- Consistent settlement-status evidence independent of buyer-declared invoice status.
- Portability across provider, bank and ERP changes.

## Consequence for Vericorvia scope

International evidence argues against creating a new invoice network, tax-clearance platform or payment rail. If the European gap is confirmed, the defensible scope is narrower:

1. reuse existing document and payment identifiers;
2. define typed relationships and lifecycle events only where current profiles cannot;
3. allow references to travel through existing invoice, payment or remittance channels;
4. define conformance at every transformation boundary;
5. minimise disclosure and avoid a central transaction-content repository;
6. provide extension/mapping paths before defining new syntax.

These are provisional design constraints. The H0–H3 decision gate remains open.
