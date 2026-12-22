# Synthetic Research Fixtures

These fixtures test whether relationships and balances survive a transformation. They contain no production, personal, bank or commercial data.

They are **not** a Vericorvia schema proposal. The JSON envelope exists only to make research scenarios executable before the design gate is passed.

## Included scenarios

| Fixture | Difficult case | Expected property |
|---|---|---|
| `simple_settlement.json` | H0 control | Existing simple reference can link one invoice and one payment. |
| `aggregate_payment.json` | DC-02 | One payment retains three separate invoice allocations. |
| `partial_credit_final.json` | DC-04 | Partial payment, credit note and final payment close one obligation without rewriting history. |
| `consumer_partial_refund.json` | DC-08 | Refund links to one returned item and original purchase/payment. |
| `lossy_flattened.json` | Negative transformation | Flattened remittance fails required typed-allocation checks. |

## Run

```bash
python3 scripts/validate_fixtures.py
```

The validator checks fixture structure, unique identifiers, relationship endpoints, allowed research relationship types and the record types they may link, allocation limits, expected open amounts and expected pass/fail outcomes.

## Transformation experiment

To test a bank or ERP mapping:

1. Generate an equivalent source message using the controlled identifiers.
2. Pass it through the transformation or product.
3. Reconstruct this research envelope from the output.
4. Run the validator.
5. Compare missing types, occurrences and allocations with the raw source.

A failing fixture identifies a boundary and invariant. It does not by itself prove market-wide failure.
