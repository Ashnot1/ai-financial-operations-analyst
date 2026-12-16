import argparse
import json
import sqlite3
from datetime import datetime
from pathlib import Path

from agent import run_agent


ROOT_DIR = Path(__file__).resolve().parents[1]

REPORT_DIR = ROOT_DIR / "reports" / "automated"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_PATH = ROOT_DIR / "database" / "meridian.db"


def validate_month_data(month):

    month_date = datetime.strptime(
        month, "%Y-%m"
    ).strftime("%Y-%m-01")

    required_tables = [
        "revenue",
        "expenses",
        "budgets",
        "operations"
    ]

    availability = {}

    with sqlite3.connect(
        DATABASE_PATH.as_uri() + "?mode=ro",
        uri=True
    ) as conn:

        for table in required_tables:

            count = conn.execute(
                f'SELECT COUNT(*) FROM "{table}" WHERE month = ?',
                (month_date,)
            ).fetchone()[0]

            availability[table] = count

    missing_tables = [
        table
        for table, count in availability.items()
        if count == 0
    ]

    return {
        "available": len(missing_tables) == 0,
        "record_counts": availability,
        "missing_tables": missing_tables
    }

def generate_report(month):
    
    validation = validate_month_data(month)

    if not validation["available"]:

        print(json.dumps({
            "status": "skipped",
            "reporting_month": month,
            "reason": "Required monthly data is unavailable.",
            "missing_tables": validation["missing_tables"],
            "record_counts": validation["record_counts"],
            "usage": {
                "input_tokens": 0,
                "output_tokens": 0
            }
        }, indent=2))

        return
    reporting_period = datetime.strptime(
        month, "%Y-%m"
    ).strftime("%B %Y")

    question = (
        f"Conduct a comprehensive financial and "
        f"operational risk investigation for "
        f"Meridian Retail Group in {reporting_period}. "
        f"Evaluate financial performance, budget "
        f"variances, regional performance, operational "
        f"metrics and significant anomalies. "
        f"Quantify findings and recommend prioritized "
        f"actions for management."
    )

    result = run_agent(
        question,
        verbose=False
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    filename = f"executive_briefing_{month}_{timestamp}"

    report_path = REPORT_DIR / f"{filename}.md"
    log_path = REPORT_DIR / f"{filename}.json"

    report_path.write_text(
        result["answer"],
        encoding="utf-8"
    )

    log_data = {
        "reporting_period": reporting_period,
        "generated_at": datetime.now().isoformat(),
        "question": question,
        "model": result["model"],
        "tool_history": result["tool_history"],
        "usage": result["usage"]
    }

    log_path.write_text(
        json.dumps(log_data, indent=2),
        encoding="utf-8"
    )

    print(json.dumps({
        "status": "success",
        "reporting_period": reporting_period,
        "report_path": str(report_path),
        "log_path": str(log_path),
        "usage": result["usage"]
    }, indent=2))


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--month",
        required=True,
        help="Reporting month in YYYY-MM format"
    )

    args = parser.parse_args()

    generate_report(args.month)