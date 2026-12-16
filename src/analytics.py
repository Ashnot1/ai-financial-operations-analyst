
from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "database" / "meridian.db"


# Central database query function
def run_query(query, params=()):

    conn = sqlite3.connect(
        DB_PATH.as_uri() + "?mode=ro",
        uri=True
    )

    try:
        return pd.read_sql_query(
            query, conn, params=params
        )
    finally:
        conn.close()


# TOOL 1: Financial summary
def get_financial_summary():

    query = """
    WITH monthly_revenue AS (
        SELECT
            month,
            SUM(revenue) AS revenue,
            SUM(cogs) AS cogs
        FROM revenue
        GROUP BY month
    ),

    monthly_expenses AS (
        SELECT
            month,
            SUM(actual_expenses) AS expenses
        FROM expenses
        GROUP BY month
    )

    SELECT
        r.month,
        ROUND(r.revenue, 2) AS revenue,
        ROUND(r.cogs, 2) AS cogs,
        ROUND(r.revenue - r.cogs, 2)
            AS gross_profit,
        ROUND(e.expenses, 2)
            AS operating_expenses,

        ROUND(
            r.revenue - r.cogs - e.expenses, 2
        ) AS operating_profit,

        ROUND(
            100.0 * (r.revenue - r.cogs)
            / NULLIF(r.revenue, 0), 2
        ) AS gross_margin_pct,

        ROUND(
            100.0 *
            (r.revenue - r.cogs - e.expenses)
            / NULLIF(r.revenue, 0), 2
        ) AS operating_margin_pct

    FROM monthly_revenue r

    JOIN monthly_expenses e
        ON r.month = e.month

    ORDER BY r.month
    """

    df = run_query(query)

    df["revenue_mom_growth_pct"] = (
        df["revenue"].pct_change() * 100
    ).round(2)

    df["revenue_yoy_growth_pct"] = (
        df["revenue"].pct_change(12) * 100
    ).round(2)

    return df


# TOOL 2: Budget variance
def get_budget_variance():

    query = """
    SELECT
        e.month,
        e.region,
        e.department,
        ROUND(e.actual_expenses, 2)
            AS actual_expenses,
        ROUND(b.budgeted_expenses, 2)
            AS budgeted_expenses,

        ROUND(
            e.actual_expenses
            - b.budgeted_expenses, 2
        ) AS variance,

        ROUND(
            100.0 *
            (e.actual_expenses - b.budgeted_expenses)
            / NULLIF(b.budgeted_expenses, 0), 2
        ) AS variance_pct

    FROM expenses e

    JOIN budgets b
        ON e.month = b.month
        AND e.region = b.region
        AND e.department = b.department

    ORDER BY e.month, variance_pct DESC
    """

    return run_query(query)


# TOOL 3: Regional performance
def get_regional_performance():

    query = """
    WITH regional_revenue AS (
        SELECT
            month,
            region,
            SUM(revenue) AS revenue,
            SUM(cogs) AS cogs
        FROM revenue
        GROUP BY month, region
    ),

    regional_expenses AS (
        SELECT
            month,
            region,
            SUM(actual_expenses) AS expenses
        FROM expenses
        GROUP BY month, region
    )

    SELECT
        r.month,
        r.region,
        ROUND(r.revenue, 2) AS revenue,
        ROUND(r.cogs, 2) AS cogs,
        ROUND(e.expenses, 2)
            AS operating_expenses,

        ROUND(
            r.revenue - r.cogs - e.expenses, 2
        ) AS operating_profit,

        ROUND(
            100.0 *
            (r.revenue - r.cogs - e.expenses)
            / NULLIF(r.revenue, 0), 2
        ) AS operating_margin_pct

    FROM regional_revenue r

    JOIN regional_expenses e
        ON r.month = e.month
        AND r.region = e.region

    ORDER BY r.region, r.month
    """

    df = run_query(query)

    df["revenue_mom_growth_pct"] = (
        df.groupby("region")["revenue"]
        .pct_change() * 100
    ).round(2)

    df["revenue_yoy_growth_pct"] = (
        df.groupby("region")["revenue"]
        .pct_change(12) * 100
    ).round(2)

    return df


# TOOL 4: Operational metrics
def get_operational_metrics():

    query = """
    SELECT
        month,
        region,
        orders,
        avg_fulfillment_days,
        returned_orders,

        ROUND(
            100.0 * returned_orders
            / NULLIF(orders, 0), 2
        ) AS return_rate_pct

    FROM operations

    ORDER BY region, month
    """

    df = run_query(query)

    df["orders_yoy_growth_pct"] = (
        df.groupby("region")["orders"]
        .pct_change(12) * 100
    ).round(2)

    return df


# TOOL 5: Product performance
def get_product_performance():

    query = """
    SELECT
        month,
        product_category,
        ROUND(SUM(revenue), 2) AS revenue,
        ROUND(SUM(cogs), 2) AS cogs,

        ROUND(
            SUM(revenue) - SUM(cogs), 2
        ) AS gross_profit,

        ROUND(
            100.0 *
            (SUM(revenue) - SUM(cogs))
            / NULLIF(SUM(revenue), 0), 2
        ) AS gross_margin_pct

    FROM revenue

    GROUP BY month, product_category

    ORDER BY product_category, month
    """

    return run_query(query)


# Test all analytical tools
if __name__ == "__main__":

    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)

    tools = {
        "FINANCIAL SUMMARY": get_financial_summary,
        "BUDGET VARIANCE": get_budget_variance,
        "REGIONAL PERFORMANCE": get_regional_performance,
        "OPERATIONAL METRICS": get_operational_metrics,
        "PRODUCT PERFORMANCE": get_product_performance
    }

    for name, function in tools.items():

        df = function()

        print(f"\n{'=' * 60}")
        print(name)
        print(f"{'=' * 60}")
        print(f"Total records: {len(df)}\n")

        latest_month = df["month"].max()

        print(
            df[df["month"] == latest_month]
            .head(5)
            .to_string(index=False)
        )

    print("\nAll analytical tools executed successfully.")
