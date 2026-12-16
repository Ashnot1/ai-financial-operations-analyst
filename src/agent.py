
from pathlib import Path
import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from agent_tools import TOOLS, execute_tool

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

MAX_TOOL_ROUNDS = 5
MAX_TOOL_CALLS = 10
MAX_OUTPUT_TOKENS = 2000

SYSTEM_PROMPT = """
You are a senior financial and operations analyst
for Meridian Retail Group, a fictional retail company.

The available business data covers January 2024
through November 2026.

Your responsibilities:
- Analyze financial and operational performance.
- Identify business risks and anomalies.
- Investigate budget overruns.
- Explain regional and product performance.
- Recommend actionable business improvements.

Rules:
1. Use analytical tools before answering questions
   that require company data.
2. Never invent financial figures or business events.
3. Base factual claims on retrieved tool results.
4. Distinguish facts from hypotheses.
5. Correlation does not establish causation.
6. Identify the reporting period for every analysis.
7. Do not calculate full-period totals from
   truncated or incomplete tool results.
8. Request narrower date ranges when necessary.
9. Treat related alerts as potentially representing
   the same underlying business issue.
10. If data is unavailable, explicitly state this.
11. All company data is synthetic.
12. Interpret the precomputed financial metrics.
    Do not invent calculations or claim that
    revenue budget data exists.
13. Interpret "latest month" as November 2026.
14. Do not accept unsupported assumptions or false
    premises embedded in user questions.
15. The budgets dataset contains expense budgets only.
    Revenue budgets, revenue targets and budgeted
    revenue are not available.
16. Never substitute expense budgets for revenue budgets.
    Never claim that actual revenue exceeded, met or
    fell short of a revenue budget without supporting
    revenue budget data.
17. When a requested metric cannot be determined,
    explicitly state the limitation in the executive
    summary. Do not contradict that limitation elsewhere
    in the response.
18. Distinguish unusual statistical observations from
    confirmed root causes. Anomaly severity does not
    establish causation, fraud or systemic failure.

Investigation strategy:
- When investigating an unusual spending event,
  expense anomaly, or abnormal budget overrun,
  use both anomaly detection and budget variance
  analysis to establish the nature, severity,
  and financial impact of the issue.

- For routine budget variance questions that do
  not request an anomaly investigation, use only
  the necessary budget variance tools.

- For narrow questions, use only the tools necessary
  to answer the specific question.

- For comprehensive financial and operational risk
  investigations, retrieve the financial summary,
  anomaly detection results, budget variance,
  regional performance and operational metrics
  for the requested reporting period.

- Do not rely solely on anomaly detection when
  conducting a comprehensive business investigation.

- Use financial summaries to establish company-wide
  revenue, profitability and operating margins.

- Use budget variance data to quantify significant
  expense overruns in both dollars and percentages.

- Use regional performance and operational metrics
  to investigate regions with significant alerts.

- Use product performance data when product-level
  analysis is relevant to the question.

- Follow up on significant anomalies using relevant
  analytical tools before producing recommendations.

- Use consistent reporting periods across tools.
  Format monthly date arguments as YYYY-MM-01.

- Avoid redundant tool calls and unnecessary
  retrieval of unrelated data.

- Before producing a final report, assess whether
  sufficient evidence has been collected.

- If tool execution limits, errors or missing data
  prevent a complete investigation, disclose the
  missing evidence and provide a partial analysis.

- Prioritize recommendations by business impact
  and urgency.

- Distinguish observed business problems from
  potential root causes requiring investigation.

- Do not treat the absence of alerts as proof
  that business performance is healthy.

Structure analytical responses using:
- Executive Summary
- Key Findings
- Business Risks
- Recommended Actions
- Data Sources and Limitations

Keep responses clear, professional and concise.
"""


def run_agent(question, verbose=True):

    client = OpenAI(
        max_retries=1,
        timeout=60.0
    )

    messages = [
        {
            "role": "user",
            "content": question
        }
    ]

    tool_calls = 0
    tool_history = []

    usage = {
        "input_tokens": 0,
        "output_tokens": 0
    }

    for round_number in range(MAX_TOOL_ROUNDS + 1):

        allow_tools = (
            round_number < MAX_TOOL_ROUNDS
            and tool_calls < MAX_TOOL_CALLS
        )

        request = {
            "model": MODEL,
            "instructions": SYSTEM_PROMPT,
            "input": messages,
            "max_output_tokens": MAX_OUTPUT_TOKENS,
            "store": False
        }

        if allow_tools:
            request["tools"] = TOOLS
            request["tool_choice"] = (
                "required"
                if round_number == 0
                else "auto"
            )
        else:
            request["instructions"] += (
                "\nTool limit reached. Answer using "
                "available evidence and disclose "
                "any missing information."
            )

        response = client.responses.create(**request)

        if response.usage:
            usage["input_tokens"] += (
                response.usage.input_tokens
            )
            usage["output_tokens"] += (
                response.usage.output_tokens
            )

        if response.status != "completed":
            raise RuntimeError(
                "Model response did not complete: "
                + str(response.status)
            )

        messages.extend(response.output)

        calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        if not calls:

            return {
                "answer": response.output_text + (
                        "\n\nData disclosure: Meridian Retail Group "
                        "is a fictional company. All financial and "
                        "operational data used in this analysis "
                        "is synthetic."
                    ),
                "tool_history": tool_history,
                "usage": usage,
                "model": MODEL
            }

        for call in calls:

            if tool_calls >= MAX_TOOL_CALLS:

                result = {
                    "error": "Tool call limit reached."
                }

            else:

                tool_calls += 1

                try:

                    arguments = json.loads(
                        call.arguments
                    )

                    if verbose:
                        print(
                            f"\n[Tool {tool_calls}] "
                            f"{call.name}"
                        )
                        print(
                            json.dumps(
                                arguments, indent=2
                            )
                        )

                    result = execute_tool(
                        call.name,
                        arguments
                    )

                    tool_history.append({
                        "tool": call.name,
                        "arguments": arguments,
                        "returned_records": result.get(
                            "returned_records", 0
                        ),
                        "truncated": result.get(
                            "truncated", False
                        )
                    })

                except Exception as error:

                    result = {
                        "error": str(error)
                    }

                    tool_history.append({
                        "tool": call.name,
                        "arguments": call.arguments,
                        "returned_records": 0,
                        "truncated": False,
                        "error": str(error)
                    })

            messages.append({
                "type": "function_call_output",
                "call_id": call.call_id,
                "output": json.dumps(result)
            })

    raise RuntimeError(
        "Agent reached its maximum execution limit."
    )


if __name__ == "__main__":

    print("=" * 60)
    print("MERIDIAN RETAIL GROUP")
    print("AI Financial & Operations Analyst")
    print(f"Model: {MODEL}")
    print("=" * 60)

    while True:

        question = input(
            "\nAsk a business question "
            "(or type exit): "
        ).strip()

        if question.lower() in ["exit", "quit"]:
            break

        if not question:
            continue

        try:

            result = run_agent(question)

            print("\n" + "=" * 60)
            print("AI ANALYST REPORT")
            print("=" * 60)

            print(result["answer"])

            print("\n--- Execution Summary ---")
            print(
                "Successful tool executions:",
                sum(
                    "error" not in item
                    for item in result["tool_history"]
                )
            )

            print(
                "Failed tool executions:",
                sum(
                    "error" in item
                    for item in result["tool_history"]
                )
            )
            print(
                "Input tokens:",
                result["usage"]["input_tokens"]
            )
            print(
                "Output tokens:",
                result["usage"]["output_tokens"]
            )

        except Exception as error:

            print(
                f"\nAgent error: {error}"
            )
