
import json
import pandas as pd

from analytics import (
    get_financial_summary,
    get_budget_variance,
    get_regional_performance,
    get_operational_metrics,
    get_product_performance
)

from anomaly_detection import detect_anomalies


# Register available analytical functions
TOOL_FUNCTIONS = {
    "get_financial_summary": get_financial_summary,
    "get_budget_variance": get_budget_variance,
    "get_regional_performance": get_regional_performance,
    "get_operational_metrics": get_operational_metrics,
    "get_product_performance": get_product_performance,
    "detect_anomalies": detect_anomalies
}


TOOL_DESCRIPTIONS = {
    "get_financial_summary":
        "Retrieve monthly company revenue, COGS, gross profit, "
        "operating expenses, operating profit, margins, "
        "and revenue growth.",

    "get_budget_variance":
        "Compare actual expenses against budgeted expenses "
        "by month, region and department.",

    "get_regional_performance":
        "Retrieve regional revenue, expenses, profitability "
        "and revenue growth.",

    "get_operational_metrics":
        "Retrieve regional orders, fulfillment times, "
        "customer returns and order growth.",

    "get_product_performance":
        "Retrieve revenue, gross profit and gross margin "
        "by product category.",

    "detect_anomalies":
        "Identify financial, operational and statistical "
        "anomalies with severity classifications."
}


# Parameters available to each tool
TOOL_FILTERS = {
    "get_financial_summary": [],
    "get_budget_variance": ["region", "department"],
    "get_regional_performance": ["region"],
    "get_operational_metrics": ["region"],
    "get_product_performance": ["product_category"],
    "detect_anomalies": ["region", "entity", "severity"]
}


FILTER_OPTIONS = {
    "region": ["North", "South", "East", "West"],
    "department": [
        "Sales", "Marketing", "Operations",
        "IT", "HR", "Finance"
    ],
    "product_category": [
        "Electronics", "Clothing",
        "Home Goods", "Accessories"
    ],
    "severity": ["Warning", "Critical"]
}


def build_tool_definition(name):

    properties = {
        "start_month": {
            "type": ["string", "null"],
            "description":
                "Start month in YYYY-MM-DD format, "
                "using the first day of the month. "
                "Null means no lower date limit."
        },
        "end_month": {
            "type": ["string", "null"],
            "description":
                "End month in YYYY-MM-DD format, "
                "using the first day of the month. "
                "Null means no upper date limit."
        }
    }

    for field in TOOL_FILTERS[name]:

        properties[field] = {
            "type": ["string", "null"],
            "description":
                f"Filter by {field}. Null means all values."
        }

        if field in FILTER_OPTIONS:
            properties[field]["enum"] = (
                FILTER_OPTIONS[field] + [None]
            )

    return {
        "type": "function",
        "name": name,
        "description": TOOL_DESCRIPTIONS[name],
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": properties,
            "required": list(properties.keys()),
            "additionalProperties": False
        }
    }


TOOLS = [
    build_tool_definition(name)
    for name in TOOL_FUNCTIONS
]


# Execute a requested analytical tool
def execute_tool(name, arguments):

    if name not in TOOL_FUNCTIONS:
        raise ValueError(f"Unknown tool: {name}")

    df = TOOL_FUNCTIONS[name]().copy()

    
    def normalize_month(value):

        if value is None:
            return None

        parsed = pd.to_datetime(
            value,
            format="%Y-%m-%d",
            errors="raise"
        )

        return parsed.strftime("%Y-%m-01")

    start = normalize_month(
        arguments.get("start_month")
    )

    end = normalize_month(
        arguments.get("end_month")
    )


    if start and end and start > end:
        raise ValueError("Invalid date range.")

    if start:
        df = df[df["month"] >= start]

    if end:
        df = df[df["month"] <= end]

    for field in TOOL_FILTERS[name]:

        value = arguments.get(field)

        if value is not None:
            df = df[
                df[field].astype(str).str.lower()
                == str(value).lower()
            ]

    total_records = len(df)

    # Prevent excessive API input
    max_records = 100

    df = df.sort_values(
        "month", ascending=False, kind="stable"
    ).head(max_records)

    records = json.loads(
        df.to_json(orient="records")
    )

    return {
        "tool": name,
        "filters": arguments,
        "total_matching_records": total_records,
        "returned_records": len(records),
        "truncated": total_records > max_records,
        "records": records
    }


# Local testing without using the OpenAI API
if __name__ == "__main__":

    result = execute_tool(
        "get_regional_performance",
        {
            "region": "West",
            "start_month": "2026-09-01",
            "end_month": "2026-11-01"
        }
    )

    print(json.dumps(result, indent=2))
    print("\nAgent tools tested successfully.")
