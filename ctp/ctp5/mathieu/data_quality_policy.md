# ShopFast Data Quality Policy (1 page)

**Version** 1.0 · **Owner** Data Governance Lead · **Approved by the Data Council on** 2026-12-02 · **Review** every 12 months

## 1. Purpose
In November a payments batch was sent in cents instead of euros, so revenue reports and the Sales dashboard showed amounts 100 times too high for a full day. This policy exists so a bad batch like that is caught by a test, not by a confused analyst.

## 2. Scope
Year 1 scope is the gold tier: payments, orders, order_items, and the fct_orders model built from them. The other tables are out of scope for now and will be reviewed in year 2.

## 3. Principles
- Every gold dataset has a named owner and a steward.
- Data is tested against documented rules before it is used downstream.
- Every gold data product is published with a data contract.
- No breaking change ships without a new major version and a deprecation period.
- Quality problems are fixed at the source, not patched downstream.

## 4. Standards
| Dimension | Standard | Threshold |
|---|---|---|
| Completeness | Required fields are filled | at least 99% of rows |
| Uniqueness | Primary keys have no duplicates | 100% unique |
| Validity | Dates are ISO and values are in the allowed list | 100% compliant |
| Timeliness | Gold tables are loaded before 06:00 Europe/Paris | at least 95% of days |

## 5. Roles (RACI)
| Activity | Owner | Steward | Custodian | Data Council |
|---|---|---|---|---|
| Define quality rules | A | R | C | I |
| Write and run tests | I | A | R | I |
| Fix issues at the source | I | A | R | I |
| Approve a breaking change | A | C | I | A |
| Track KPIs | I | R | I | A |

## 6. Incident handling
| Severity | Example | Response |
|---|---|---|
| SEV1 | Wrong financial data in production | Alert owner and Finance within 1 hour |
| SEV2 | Gold dataset late or partial | Alert owner within 4 hours |
| SEV3 | Minor issue, no downstream impact | Ticket opened within 2 business days |

## 7. Procedures (HOW, links)
Contract: [payments.yaml](payments.yaml). Test results: [test_outputs.txt](test_outputs.txt). Breaking change checks: [breaking_outputs.txt](breaking_outputs.txt).
CI runs lint, then test, then breaking on every pull request that touches a contract.

## 8. Exceptions and review
Exceptions to this policy are granted only by the Data Council, for a maximum of 90 days, after which they are reviewed and either closed or renewed.
