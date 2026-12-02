Hi Paul, Karim. Your PR renames `amount` to `amount_cents` and changes its type, that is a breaking change, so CI blocks it.
Plan instead: 1.1.0 on 2026-12-08 adds `amount_cents` as optional, both columns filled in parallel, `amount` is deprecated from this version.
Consumers (fct_orders, Finance monthly report, Sales dashboard) migrate to `amount_cents` by 2027-01-15, right after the December close.
2.0.0 on 2027-02-01 removes `amount`, makes `amount_cents` required, and rewrites the quality rules in cents.
Per CODEOWNERS, the contract change needs approval from both `@shopfast/payments-team` and `@shopfast/finance-data`.
