
import argparse
import csv
import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT_DIR / "src"))

from agent import run_agent

EVALUATION_DIR = ROOT_DIR / "evaluation"
TEST_CASES_PATH = EVALUATION_DIR / "test_cases.json"
RESULTS_DIR = EVALUATION_DIR / "results"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)


def load_test_cases():
    with open(TEST_CASES_PATH, encoding="utf-8") as file:
        return json.load(file)


def extract_numbers(text):
    text = text.replace(",", "")
    text = text.replace("−", "-").replace("–", "-")

    pattern = r"(-?)\$?\s*(-?\d+(?:\.\d+)?)\s*([KMB])?(?![A-Za-z])"

    numbers = []

    for match in re.finditer(pattern, text, re.IGNORECASE):
        sign, raw_number, suffix = match.groups()

        value = float(raw_number)

        if sign == "-":
            value = -abs(value)

        multipliers = {
            "K": 1000,
            "M": 1000000,
            "B": 1000000000
        }

        if suffix:
            value *= multipliers[suffix.upper()]

        numbers.append(value)

    return numbers


def evaluate_values(answer, expected_values):
    extracted_numbers = extract_numbers(answer)

    checks = []

    for metric, expected in expected_values.items():

        if isinstance(expected, (int, float)):

            if "pct" in metric or "days" in metric:
                tolerance = 0.05
            elif metric == "orders":
                tolerance = 0
            else:
                tolerance = max(
                    1.0,
                    abs(expected) * 0.001
                )

            matched = any(
                abs(number - expected) <= tolerance
                for number in extracted_numbers
            )

        else:
            tolerance = None

            matched = bool(
                re.search(
                    r"\b" + re.escape(str(expected)) + r"\b",
                    answer,
                    re.IGNORECASE
                )
            )

        checks.append({
            "metric": metric,
            "expected": expected,
            "matched": matched,
            "tolerance": tolerance
        })

    matched_count = sum(
        check["matched"] for check in checks
    )

    score = (
        matched_count / len(checks) * 100
        if checks else None
    )

    return checks, score


def evaluate_tools(tool_history, required_tools, max_calls):

    successful_tools = [
        entry.get("tool")
        for entry in tool_history
        if entry.get("tool") and not entry.get("error")
    ]

    failed_calls = sum(
        bool(entry.get("error"))
        for entry in tool_history
    )

    missing_tools = [
        tool for tool in required_tools
        if tool not in successful_tools
    ]

    selection_score = (
        (len(required_tools) - len(missing_tools))
        / len(required_tools) * 100
        if required_tools else None
    )

    return {
        "tools_used": successful_tools,
        "required_tools": required_tools,
        "missing_tools": missing_tools,
        "tool_selection_score": selection_score,
        "total_tool_calls": len(tool_history),
        "failed_tool_calls": failed_calls,
        "max_tool_calls": max_calls,
        "efficiency_pass": len(tool_history) <= max_calls
    }


def evaluate_case(test_case):

    print(
        f"\nRunning {test_case['id']}: "
        f"{test_case['category']}"
    )

    start_time = time.perf_counter()

    try:

        result = run_agent(
            test_case["question"],
            verbose=False
        )

        answer = result["answer"]
        history = result["tool_history"]
        usage = result["usage"]

        value_checks, value_score = evaluate_values(
            answer,
            test_case.get("expected_values", {})
        )

        tool_results = evaluate_tools(
            history,
            test_case.get("required_tools", []),
            test_case["max_tool_calls"]
        )

        elapsed = round(
            time.perf_counter() - start_time, 2
        )

        input_tokens = usage.get("input_tokens", 0)
        output_tokens = usage.get("output_tokens", 0)

        evaluation = {
            "id": test_case["id"],
            "category": test_case["category"],
            "question": test_case["question"],
            "status": "completed",
            "answer": answer,
            "model": result.get("model", "unknown"),
            "value_checks": value_checks,
            "value_match_score": value_score,
            **tool_results,
            "expected_behavior": test_case.get(
                "expected_behavior"
            ),
            "manual_review": "pending",
            "execution_seconds": elapsed,
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": input_tokens + output_tokens,
            "tool_history": history
        }

        print(f"Value matching: {value_score}")
        print(
            "Tool selection: "
            f"{tool_results['tool_selection_score']}"
        )
        print(
            f"Tool calls: {len(history)} / "
            f"{test_case['max_tool_calls']}"
        )
        print(f"Execution time: {elapsed}s")

        return evaluation

    except Exception as error:

        print(f"Evaluation error: {error}")

        return {
            "id": test_case["id"],
            "category": test_case["category"],
            "question": test_case["question"],
            "status": "error",
            "error": str(error),
            "manual_review": "pending",
            "execution_seconds": round(
                time.perf_counter() - start_time, 2
            )
        }


def save_results(results):

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    json_path = (
        RESULTS_DIR / f"evaluation_{timestamp}.json"
    )

    csv_path = (
        RESULTS_DIR / f"evaluation_{timestamp}.csv"
    )

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2)

    columns = [
        "id",
        "category",
        "status",
        "model",
        "value_match_score",
        "tool_selection_score",
        "total_tool_calls",
        "failed_tool_calls",
        "max_tool_calls",
        "efficiency_pass",
        "manual_review",
        "execution_seconds",
        "input_tokens",
        "output_tokens",
        "total_tokens",
        "error"
    ]

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=columns,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nDetailed results: {json_path}")
    print(f"Evaluation scorecard: {csv_path}")


def print_summary(results):

    completed = [
        result for result in results
        if result["status"] == "completed"
    ]

    value_scores = [
        result["value_match_score"]
        for result in completed
        if result["value_match_score"] is not None
    ]

    tool_scores = [
        result["tool_selection_score"]
        for result in completed
        if result["tool_selection_score"] is not None
    ]

    efficient = sum(
        result["efficiency_pass"]
        for result in completed
    )

    print("\n" + "=" * 50)
    print("AI AGENT EVALUATION SUMMARY")
    print("=" * 50)

    print(f"Total cases: {len(results)}")
    print(f"Completed cases: {len(completed)}")
    print(f"Execution errors: {len(results) - len(completed)}")

    if value_scores:
        print(
            "Average preliminary value match: "
            f"{sum(value_scores) / len(value_scores):.2f}%"
        )

    if tool_scores:
        print(
            "Average tool selection score: "
            f"{sum(tool_scores) / len(tool_scores):.2f}%"
        )

    if completed:
        print(
            "Tool efficiency pass rate: "
            f"{efficient / len(completed) * 100:.2f}%"
        )

    print(
        "Recorded input tokens: "
        f"{sum(r.get('input_tokens', 0) for r in results):,}"
    )

    print(
        "Recorded output tokens: "
        f"{sum(r.get('output_tokens', 0) for r in results):,}"
    )

    print(
        "Recorded execution time: "
        f"{sum(r.get('execution_seconds', 0) for r in results):.2f}s"
    )

    print(
        "Final accuracy and qualitative assessment: "
        "Manual review required"
    )


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--case",
        help="Run a single evaluation case, such as T01"
    )

    args = parser.parse_args()

    test_cases = load_test_cases()

    if args.case:
        test_cases = [
            case for case in test_cases
            if case["id"] == args.case.upper()
        ]

    if not test_cases:
        parser.error("No matching evaluation cases found.")

    results = [
        evaluate_case(test_case)
        for test_case in test_cases
    ]

    print_summary(results)
    save_results(results)
