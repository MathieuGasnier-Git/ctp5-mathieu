import matplotlib.pyplot as plt
import pandas as pd

snapshots = pd.read_csv("governance_metrics_snapshots.csv", index_col="week")

KPIS = [
    {
        "kpi": "Ownership coverage",
        "definition_plain_words": "% of models with a named owner",
        "formula_from_snapshots": "models_with_owner / models_total",
        "target": 95,
        "owner_who_acts_when_red": "CDO",
        "num": "models_with_owner",
        "den": "models_total",
    },
    {
        "kpi": "Documentation coverage",
        "definition_plain_words": "% of columns with a documented description",
        "formula_from_snapshots": "columns_documented / columns_total",
        "target": 90,
        "owner_who_acts_when_red": "Data Steward",
        "num": "columns_documented",
        "den": "columns_total",
    },
    {
        "kpi": "PII protection",
        "definition_plain_words": "% of PII columns masked for analysts",
        "formula_from_snapshots": "pii_columns_masked_for_analysts / pii_columns_total",
        "target": 100,
        "owner_who_acts_when_red": "DPO",
        "num": "pii_columns_masked_for_analysts",
        "den": "pii_columns_total",
    },
    {
        "kpi": "Quality test pass rate",
        "definition_plain_words": "% of quality tests that pass",
        "formula_from_snapshots": "quality_tests_passing / quality_tests_total",
        "target": 95,
        "owner_who_acts_when_red": "Data Platform Lead",
        "num": "quality_tests_passing",
        "den": "quality_tests_total",
    },
    {
        "kpi": "Timeliness",
        "definition_plain_words": "% of gold loads delivered on time",
        "formula_from_snapshots": "gold_loads_on_time / gold_loads_total",
        "target": 95,
        "owner_who_acts_when_red": "Data Platform Lead",
        "num": "gold_loads_on_time",
        "den": "gold_loads_total",
    },
    {
        "kpi": "Access review",
        "definition_plain_words": "% of open access grants reviewed in the last 90 days",
        "formula_from_snapshots": "access_grants_reviewed_last_90d / open_access_grants",
        "target": 100,
        "owner_who_acts_when_red": "Security Lead",
        "num": "access_grants_reviewed_last_90d",
        "den": "open_access_grants",
    },
    {
        "kpi": "DSAR on time",
        "definition_plain_words": "% of DSAR requests closed within 30 days (N/A if none received)",
        "formula_from_snapshots": "dsar_closed_within_30d / dsar_received",
        "target": 100,
        "owner_who_acts_when_red": "DPO",
        "num": "dsar_closed_within_30d",
        "den": "dsar_received",
    },
]

ACTIONS_IF_RED = {
    "Timeliness": "Data Platform Lead to fix the gold load schedule and add a late-load alert by 2026-12-15.",
    "Access review": "Security Lead to clear the backlog of access grant reviews by 2026-12-15.",
}


def pct(row, num, den):
    if row[den] == 0:
        return None
    return 100 * row[num] / row[den]


def rag(value, target):
    if value is None:
        return "N/A"
    if value >= target:
        return "GREEN"
    if value >= target - 10:
        return "AMBER"
    return "RED"


rows = []
for kpi in KPIS:
    values = [pct(snapshots.loc[week], kpi["num"], kpi["den"]) for week in snapshots.index]
    value_w43, value_w48 = values[0], values[-1]
    status = rag(value_w48, kpi["target"])
    trend = ">".join(
        "N/A" if v is None else str(round(v)) for v in values
    )
    rows.append({
        "kpi": kpi["kpi"],
        "definition_plain_words": kpi["definition_plain_words"],
        "formula_from_snapshots": kpi["formula_from_snapshots"],
        "target": f"{kpi['target']}%",
        "owner_who_acts_when_red": kpi["owner_who_acts_when_red"],
        "value_W43": "N/A" if value_w43 is None else round(value_w43, 1),
        "value_W48": "N/A" if value_w48 is None else round(value_w48, 1),
        "status_RAG": status,
        "trend_6_weeks": trend,
        "action_if_red": ACTIONS_IF_RED.get(kpi["kpi"], "") if status == "RED" else "",
    })

kpis_df = pd.DataFrame(rows)
kpis_df.to_csv("governance_kpis.csv", index=False)
print(kpis_df.to_string(index=False))

weeks = [w.replace("2026-", "") for w in snapshots.index]
fig, axes = plt.subplots(2, 4, figsize=(14, 6))
for ax, kpi in zip(axes.flat, KPIS):
    values = [pct(snapshots.loc[week], kpi["num"], kpi["den"]) for week in snapshots.index]
    ax.plot(weeks, values, marker="o", color="#257de0", linewidth=2)
    ax.axhline(kpi["target"], color="#9c9c9c", linestyle="--", linewidth=1)
    ax.set_title(kpi["kpi"], fontsize=9)
    ax.set_ylim(0, 105)
    ax.tick_params(axis="x", labelsize=7)
    ax.tick_params(axis="y", labelsize=7)
axes.flat[-1].axis("off")
fig.suptitle("ShopFast governance KPIs, W43 to W48 (dashed line = target)")
fig.tight_layout()
fig.savefig("kpi_trend.png", dpi=150)
