
from pathlib import Path

import numpy as np
import pandas as pd

# Reproducible random data
rng = np.random.default_rng(42)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "raw"
OUTPUT.mkdir(parents=True, exist_ok=True)

months = pd.date_range(
    "2024-01-01",
    "2026-11-01",
    freq="MS"
)

regions = ["North", "South", "East", "West"]

departments = [
    "Sales",
    "Marketing",
    "Operations",
    "IT",
    "HR",
    "Finance"
]

products = {
    "Electronics": 85000,
    "Clothing": 60000,
    "Home Goods": 45000,
    "Accessories": 30000
}

department_budgets = {
    "Sales": 35000,
    "Marketing": 25000,
    "Operations": 50000,
    "IT": 18000,
    "HR": 15000,
    "Finance": 12000
}

region_factors = {
    "North": 1.10,
    "South": 0.95,
    "East": 1.15,
    "West": 0.90
}

revenue_rows = []
expense_rows = []
budget_rows = []
operations_rows = []

for index, month in enumerate(months):

    growth = 1 + index * 0.008

    # Holiday shopping seasonality
    seasonality = (
        1.25 if month.month in [11, 12]
        else 1.0
    )

    for region in regions:

        factor = region_factors[region]

        # REVENUE DATA
        for product, base in products.items():

            revenue = (
                base
                * factor
                * growth
                * seasonality
                * rng.uniform(0.90, 1.10)
            )

            # Intentional regional revenue decline
            if (
                region == "West"
                and month >= pd.Timestamp("2026-09-01")
            ):
                revenue *= 0.75

            cogs = revenue * rng.uniform(0.38, 0.48)

            revenue_rows.append({
                "month": month,
                "region": region,
                "product_category": product,
                "revenue": round(revenue, 2),
                "cogs": round(cogs, 2)
            })

        # EXPENSE AND BUDGET DATA
        for department in departments:

            budget = (
                department_budgets[department]
                * factor
                * growth
            )

            actual = budget * rng.uniform(0.92, 1.08)

            # Intentional marketing budget overrun
            if (
                department == "Marketing"
                and month >= pd.Timestamp("2026-09-01")
            ):
                actual *= 1.35

            # Intentional IT expense spike
            if (
                department == "IT"
                and region == "North"
                and month == pd.Timestamp("2026-10-01")
            ):
                actual *= 2.0

            budget_rows.append({
                "month": month,
                "region": region,
                "department": department,
                "budgeted_expenses": round(budget, 2)
            })

            expense_rows.append({
                "month": month,
                "region": region,
                "department": department,
                "actual_expenses": round(actual, 2)
            })

        # OPERATIONS DATA
        orders = int(
            1800
            * factor
            * growth
            * seasonality
            * rng.uniform(0.90, 1.10)
        )

        fulfillment_days = rng.uniform(2.0, 4.0)
        return_rate = rng.uniform(0.03, 0.07)

        if (
            region == "West"
            and month >= pd.Timestamp("2026-09-01")
        ):
            orders = int(orders * 0.75)
            fulfillment_days *= 1.8
            return_rate *= 1.6

        operations_rows.append({
            "month": month,
            "region": region,
            "orders": orders,
            "avg_fulfillment_days": round(
                fulfillment_days, 2
            ),
            "returned_orders": int(orders * return_rate)
        })

# Department reference table
department_data = pd.DataFrame({
    "department_id": range(1, len(departments) + 1),
    "department": departments
})

# Convert records to DataFrames
datasets = {
    "revenue": pd.DataFrame(revenue_rows),
    "expenses": pd.DataFrame(expense_rows),
    "budgets": pd.DataFrame(budget_rows),
    "operations": pd.DataFrame(operations_rows),
    "departments": department_data
}

# Save datasets
for name, df in datasets.items():

    path = OUTPUT / f"{name}.csv"
    df.to_csv(path, index=False)

    print(f"{name}: {len(df):,} rows generated")

print("\nAll datasets generated successfully.")
