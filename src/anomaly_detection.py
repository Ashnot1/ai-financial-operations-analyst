
from pathlib import Path
import pandas as pd

from analytics import (
    get_budget_variance,
    get_regional_performance,
    get_operational_metrics
)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "processed"

OUTPUT.mkdir(parents=True, exist_ok=True)


def detect_anomalies():

    alerts = []

    def add_alert(
        month,
        category,
        region,
        entity,
        metric,
        value,
        threshold,
        severity,
        description
    ):

        alerts.append({
            "month": month,
            "category": category,
            "region": region,
            "entity": entity,
            "metric": metric,
            "value": round(float(value), 2),
            "threshold": threshold,
            "severity": severity,
            "description": description
        })

    # 1. Budget variance anomalies
    budget = get_budget_variance()

    for _, row in budget.iterrows():

        value = row["variance_pct"]

        if value >= 15:

            severity = (
                "Critical" if value >= 30
                else "Warning"
            )

            add_alert(
                row["month"],
                "Financial",
                row["region"],
                row["department"],
                "Budget overrun %",
                value,
                30 if severity == "Critical" else 15,
                severity,
                f"{row['department']} exceeded its "
                f"expense budget by {value:.2f}%."
            )

    # 2. Regional revenue anomalies
    regional = get_regional_performance()

    for _, row in regional.iterrows():

        value = row["revenue_yoy_growth_pct"]

        if pd.notna(value) and value <= -10:

            severity = (
                "Critical" if value <= -20
                else "Warning"
            )

            add_alert(
                row["month"],
                "Financial",
                row["region"],
                row["region"],
                "Revenue YoY growth %",
                value,
                -20 if severity == "Critical" else -10,
                severity,
                f"Regional revenue declined by "
                f"{abs(value):.2f}% year over year."
            )

    # 3. Operational anomalies
    operations = get_operational_metrics()

    for _, row in operations.iterrows():

        growth = row["orders_yoy_growth_pct"]
        fulfillment = row["avg_fulfillment_days"]
        returns = row["return_rate_pct"]

        if pd.notna(growth) and growth <= -10:

            severity = (
                "Critical" if growth <= -20
                else "Warning"
            )

            add_alert(
                row["month"],
                "Operational",
                row["region"],
                row["region"],
                "Order YoY growth %",
                growth,
                -20 if severity == "Critical" else -10,
                severity,
                f"Orders declined by "
                f"{abs(growth):.2f}% year over year."
            )

        if fulfillment >= 4:

            severity = (
                "Critical" if fulfillment >= 6
                else "Warning"
            )

            add_alert(
                row["month"],
                "Operational",
                row["region"],
                row["region"],
                "Average fulfillment days",
                fulfillment,
                6 if severity == "Critical" else 4,
                severity,
                f"Average fulfillment time reached "
                f"{fulfillment:.2f} days."
            )

        if returns >= 8:

            severity = (
                "Critical" if returns >= 10
                else "Warning"
            )

            add_alert(
                row["month"],
                "Operational",
                row["region"],
                row["region"],
                "Customer return rate %",
                returns,
                10 if severity == "Critical" else 8,
                severity,
                f"Customer return rate reached "
                f"{returns:.2f}%."
            )

    # 4. Statistical expense anomalies

    budget = budget.sort_values(
        ["region", "department", "month"]
    ).copy()

    groups = budget.groupby(
        ["region", "department"]
    )["variance_pct"]

    # Use only previous months as the baseline
    budget["historical_mean"] = groups.transform(
        lambda x: x.shift(1).rolling(
            12, min_periods=12
        ).mean()
    )

    budget["historical_std"] = groups.transform(
        lambda x: x.shift(1).rolling(
            12, min_periods=12
        ).std()
    )

    budget["z_score"] = (
        budget["variance_pct"]
        - budget["historical_mean"]
    ) / budget["historical_std"].replace(0, float("nan"))

    for _, row in budget.iterrows():

        z = row["z_score"]

        if pd.notna(z) and abs(z) >= 2:

            severity = (
                "Critical" if abs(z) >= 3
                else "Warning"
            )

            add_alert(
                row["month"],
                "Statistical",
                row["region"],
                row["department"],
                "Expense variance Z-score",
                z,
                3 if severity == "Critical" else 2,
                severity,
                f"Expense variance is {abs(z):.2f} "
                f"standard deviations from its "
                f"historical average."
            )

    columns = [
        "month", "category", "region", "entity",
        "metric", "value", "threshold",
        "severity", "description"
    ]

    df = pd.DataFrame(alerts, columns=columns)

    if not df.empty:

        severity_order = {
            "Critical": 0,
            "Warning": 1
        }

        df["severity_order"] = (
            df["severity"].map(severity_order)
        )

        df = df.sort_values(
            ["month", "severity_order", "category"],
            ascending=[False, True, True]
        )

        df = df.drop(columns="severity_order")

    return df.reset_index(drop=True)


if __name__ == "__main__":

    anomalies = detect_anomalies()

    anomalies.to_csv(
        OUTPUT / "anomalies.csv",
        index=False
    )

    print("\nANOMALY DETECTION RESULTS")
    print("=" * 60)

    print(f"\nTotal alerts: {len(anomalies)}")

    if not anomalies.empty:

        print("\nAlerts by severity:")
        print(anomalies["severity"].value_counts())

        print("\nAlerts by category:")
        print(anomalies["category"].value_counts())

        recent = anomalies[
            anomalies["month"] >= "2026-09-01"
        ]

        print("\nLATEST ALERTS: SEPTEMBER - NOVEMBER 2026\n")

        print(
            recent[
                [
                    "month",
                    "region",
                    "entity",
                    "metric",
                    "value",
                    "severity"
                ]
            ].to_string(index=False)
        )

    print("\nAnomalies exported successfully.")
