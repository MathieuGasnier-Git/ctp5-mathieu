# CTP5 - Contracts, policies and metrics (Mathieu)

ShopFast payments data contract, breaking change check, data quality policy and governance KPIs.

## Contents

- `payments.yaml`: ODCS data contract for the payments table, version 1.0.0.
- `payments_v1_1_0_cents.yaml`: migration step that adds the optional `amount_cents` field, version 1.1.0.
- `payments_v2_PROPOSED.yaml`, `payments_v1_1_nonbreaking.yaml`: copies of the two candidate contracts used to test the breaking change detection.
- `reply_payments_team.md`: short reply to the payments team about their breaking PR.
- `test_outputs.txt`: output of lint and test commands on `payments.yaml`.
- `breaking_outputs.txt`: output of the breaking change and changelog commands.
- `data_quality_policy.md`: one page data quality policy for the gold tier.
- `kpis.py`, `governance_kpis.csv`, `governance_metrics_snapshots.csv`, `kpi_trend.png`: governance KPI scorecard and the script that builds it.
- `maturity_assessment.csv`: governance maturity scoring on 18 Nov and 2 Dec.
- `data/`: copies of `payments.csv` and `payments_batch_2.csv` so the contract is self contained.

## Reproduce

All commands below run from this folder, with the project venv active.

```
source ../../../.venv/bin/activate
datacontract lint payments.yaml
datacontract test --server history payments.yaml
datacontract test --server batch_2 payments.yaml
datacontract breaking payments.yaml payments_v2_PROPOSED.yaml
datacontract breaking payments.yaml payments_v1_1_nonbreaking.yaml
datacontract breaking payments.yaml payments_v1_1_0_cents.yaml
python3 kpis.py
```

## Results

- `test --server history` passes: the historical payments respect every rule (amounts in euros, valid method/currency/status).
- `test --server batch_2` fails: that batch has amounts around 100x too high (a cents export, mean 18,922 instead of about 236), caught by the two SQL rules on `amount`.
- `breaking` against `payments_v2_PROPOSED.yaml` exits 1 (renaming `amount` to `amount_cents` and changing its type is breaking). Against `payments_v1_1_nonbreaking.yaml` and `payments_v1_1_0_cents.yaml` it exits 0 (both only add optional fields).
- `python3 kpis.py` writes `governance_kpis.csv` and `kpi_trend.png`; Timeliness (80%) and Access review (75%) come out RED in week 48.

## CODEOWNERS

Per the CODEOWNERS rule for `/contracts/payments.yaml`, a change to the payments contract must be approved by both `@shopfast/payments-team` (the producer) and `@shopfast/finance-data` (the main consumer).
