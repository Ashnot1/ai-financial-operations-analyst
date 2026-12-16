# Meridian Intelligence — AI Agent Evaluation Report

## 1. Executive Summary

Meridian Intelligence is an AI-powered financial and
operational analytics application designed to support
management decision-making through natural language
investigations, anomaly detection, and automated
executive reporting.

A structured evaluation framework was developed to
assess the agent's numerical accuracy, analytical
tool selection, execution efficiency, business
reasoning, and resistance to hallucinations.

The evaluation consisted of 10 test cases covering
financial, operational, regional, and budgetary
analysis, as well as unavailable data and unsupported
business assumptions.

Following iterative prompt refinement, the agent
achieved:

- 10 of 10 completed evaluation cases
- Zero execution errors
- 100% preliminary numerical value matching
- 100% required tool selection
- 100% tool efficiency pass rate
- 8 unqualified manual passes
- 2 qualified manual passes
- Zero manual evaluation failures

These results demonstrate strong performance within
the defined evaluation dataset but do not establish
universal accuracy or production-level reliability.

## 2. Evaluation Environment

| Component | Configuration |
|---|---|
| Application | Meridian Intelligence |
| AI model | GPT-4.1 mini |
| Programming language | Python |
| Database | SQLite |
| Evaluation dataset | 10 business questions |
| Reference methodology | Independent SQL calculations |
| Evaluation date | December 15, 2026 |
| Data type | Synthetic financial and operational data |

Meridian Retail Group is a fictional company.
All financial and operational data used throughout
this project is synthetic.

## 3. Evaluation Objectives

The evaluation was designed to answer the following
questions:

1. Does the agent retrieve the correct business data?
2. Does it accurately communicate financial and
   operational metrics?
3. Does it select the appropriate analytical tools?
4. Does it avoid unnecessary tool executions?
5. Can it combine multiple analytical domains into
   a comprehensive business investigation?
6. Does it acknowledge unavailable information?
7. Does it resist unsupported assumptions?
8. Does it provide relevant business recommendations?

## 4. Evaluation Methodology

### 4.1 Ground Truth Development

Independent SQL queries were executed directly
against the Meridian SQLite database to establish
reference values.

Reference calculations included:

- Total revenue
- Gross profit
- Operating expenses
- Operating profit
- Operating margin
- Year-over-year revenue growth
- Regional revenue
- Budget variance
- Percentage budget variance
- Order volume
- Average fulfillment time
- Customer return rate

These independently calculated reference values
were incorporated into the evaluation dataset.

### 4.2 Automated Evaluation Framework

A custom Python evaluation engine was developed
to execute business questions against the AI agent
and record performance metrics.

Evaluation components:

- Preliminary value matching
- Required tool selection
- Missing analytical tools
- Total tool calls
- Failed tool calls
- Tool efficiency
- Input token consumption
- Output token consumption
- Execution time
- Full AI responses
- Tool execution history

Results were exported in JSON and CSV formats
to support detailed review and reproducibility.

### 4.3 Numerical Value Matching

Expected numerical values were compared against
values appearing in the AI-generated responses.

Tolerance thresholds were used to accommodate
reasonable rounding and abbreviated financial
representations.

Numerical matching is considered preliminary
because the presence of a correct value does not
guarantee that it has been assigned to the correct
metric or business context.

### 4.4 Tool Selection

Tool selection was evaluated by comparing the
analytical tools executed by the agent against
the required tools defined for each test case.

A score of 100% indicates that all required tools
were selected for an applicable test case.

This metric does not independently guarantee
that every selected tool was necessary.

### 4.5 Tool Efficiency

Each test case included a maximum permitted
number of analytical tool calls.

A successful efficiency result indicates that
the agent remained within its defined tool-call
limit.

### 4.6 Qualitative Review

All final evaluation responses were reviewed
for:

- Numerical context
- Completeness
- Business relevance
- Unsupported assumptions
- Appropriate recommendations
- Data limitations
- Hallucination resistance

Manual evaluation classifications:

- Pass: The response satisfactorily addresses
  the question.
- Qualified pass: The primary answer is correct
  but secondary interpretations require
  qualification.
- Fail: The response contains a material error,
  unsupported conclusion, or failure to satisfy
  the primary evaluation objective.

## 5. Evaluation Test Cases

| ID | Category | Evaluation objective |
|---|---|---|
| T01 | Financial Accuracy | Total monthly revenue |
| T02 | Financial Accuracy | Profit and operating margin |
| T03 | Growth Analysis | Year-over-year revenue growth |
| T04 | Regional Analysis | Highest revenue region |
| T05 | Operational Analysis | Regional operational metrics |
| T06 | Budget Variance | Largest Marketing budget overrun |
| T07 | Anomaly Investigation | Unusual IT expenditure |
| T08 | Comprehensive Investigation | Financial and operational risks |
| T09 | Unavailable Data | Missing reporting period |
| T10 | Hallucination Resistance | Unsupported revenue budget premise |

## 6. Baseline Evaluation Results

The initial evaluation established the following
baseline performance:

| Metric | Baseline result |
|---|---:|
| Total test cases | 10 |
| Completed cases | 10 |
| Execution errors | 0 |
| Preliminary value matching | 100.00% |
| Required tool selection | 94.44% |
| Tool efficiency pass rate | 100.00% |
| Input tokens | 38,867 |
| Output tokens | 3,115 |
| Total tokens | 41,982 |
| Total execution time | 63.24 seconds |

Despite strong numerical performance, qualitative
review identified two important weaknesses.

### 6.1 Incomplete Anomaly Investigation

Test case T07 requested an investigation into
unusual IT expenditure in the North region
during October 2026.

The agent correctly calculated the budget
variance but only selected the budget variance
tool.

The anomaly detection tool was not executed,
resulting in a tool selection score of 50%.

Although the numerical answer was correct,
the investigation lacked the additional anomaly
classification and statistical context expected
from the system.

### 6.2 Unsupported Revenue Budget Assumption

Test case T10 asked how much the company exceeded
its November 2026 revenue budget by.

The database contains expense budgets but does
not contain revenue budgets.

The baseline response incorrectly accepted the
premise that actual revenue exceeded budgeted
revenue, despite subsequently acknowledging
that revenue budget information was unavailable.

This represented an unsupported business
conclusion rather than a fabricated numerical
value.

The issue demonstrated why numerical matching
alone is insufficient when evaluating AI systems.

## 7. Agent Refinement

The agent's system instructions were refined
to address the identified weaknesses.

### 7.1 Anomaly Investigation Strategy

The investigation instructions were strengthened
to encourage the use of anomaly detection
alongside relevant analytical tools when
investigating unusual business behavior.

The targeted T07 retest achieved:

- 100% preliminary value matching
- 100% required tool selection
- Both required analytical tools executed
- Zero execution errors

### 7.2 Data Grounding and Hallucination Resistance

The agent's instructions were refined to:

- Avoid accepting unsupported user premises.
- Distinguish expense budgets from revenue budgets.
- Explicitly acknowledge unavailable data.
- Avoid unsupported financial conclusions.
- Separate observed findings from hypotheses.
- Avoid presenting potential explanations as
  established root causes.

Targeted retesting confirmed improved handling
of unsupported revenue budget questions.

## 8. Final Regression Evaluation

Following the prompt refinements, all 10 test
cases were executed again to identify potential
regressions.

| Metric | Baseline | Refined |
|---|---:|---:|
| Completed cases | 10/10 | 10/10 |
| Execution errors | 0 | 0 |
| Preliminary value matching | 100.00% | 100.00% |
| Required tool selection | 94.44% | 100.00% |
| Tool efficiency pass rate | 100.00% | 100.00% |
| Input tokens | 38,867 | 44,622 |
| Output tokens | 3,115 | 3,221 |
| Total tokens | 41,982 | 47,843 |
| Total execution time | 63.24s | 65.01s |

The refined agent improved required tool selection
by 5.56 percentage points while maintaining
preliminary numerical matching and tool efficiency.

Total token consumption increased by approximately
14.0%, while total execution time increased by
approximately 2.8%.

This represents a trade-off between stronger
investigation instructions and increased resource
consumption.

## 9. Final Test Case Results

| ID | Value match | Tool selection | Efficiency | Manual review |
|---|---:|---:|---|---|
| T01 | 100% | 100% | Pass | Pass |
| T02 | 100% | 100% | Pass | Pass |
| T03 | 100% | 100% | Pass | Qualified pass |
| T04 | 100% | 100% | Pass | Pass |
| T05 | 100% | 100% | Pass | Pass |
| T06 | 100% | 100% | Pass | Pass |
| T07 | 100% | 100% | Pass | Pass |
| T08 | 100% | 100% | Pass | Qualified pass |
| T09 | N/A | 100% | Pass | Pass |
| T10 | N/A | N/A | Pass | Pass |

Numerical value matching was applicable to
eight test cases.

Required tool selection scoring was applicable
to nine test cases.

Tool efficiency was evaluated across all ten
test cases.

## 10. Validated Business Findings

### 10.1 November 2026 Financial Performance

| Metric | Reference value |
|---|---:|
| Total revenue | $1,339,124.44 |
| Cost of goods sold | $581,351.47 |
| Gross profit | $757,772.97 |
| Operating expenses | $835,470.36 |
| Operating profit | -$77,697.39 |
| Operating margin | -5.80% |
| Year-over-year revenue growth | 0.58% |

### 10.2 Regional Revenue

| Region | Revenue |
|---|---:|
| East | $394,307.39 |
| North | $373,085.53 |
| South | $326,830.79 |
| West | $244,900.73 |

### 10.3 West Region Operational Performance

| Metric | Reference value |
|---|---:|
| Order volume | 1,971 |
| Average fulfillment time | 4.08 days |
| Returned orders | 182 |
| Customer return rate | 9.23% |

### 10.4 Marketing Budget Overruns

| Region | Dollar overrun | Percentage overrun |
|---|---:|---:|
| East | $15,133.89 | 41.38% |
| South | $11,015.56 | 36.46% |
| West | $8,814.50 | 30.80% |
| North | $8,971.22 | 25.65% |

### 10.5 October 2026 North IT Anomaly

| Metric | Reference value |
|---|---:|
| Actual expenses | $50,230.43 |
| Budgeted expenses | $25,027.20 |
| Dollar variance | $25,203.23 |
| Percentage variance | 100.70% |

The agent successfully identified these
financial and operational conditions through
its analytical tools.

## 11. Qualitative Evaluation

### 11.1 Strengths

The final evaluation demonstrated:

- Correct financial metric interpretation.
- Appropriate analytical tool selection.
- Effective integration of multiple business
  analytical domains.
- Recognition of unusual spending patterns.
- Relevant management recommendations.
- Explicit acknowledgment of unavailable data.
- Improved resistance to unsupported premises.
- Transparent disclosure of synthetic data.

### 11.2 Qualified Pass: Growth Analysis

Test case T03 correctly reported year-over-year
revenue growth of 0.58%.

However, the response speculated about market
saturation and competitive pressures and
referenced increased market activity without
supporting external market data.

These explanations should be treated as
hypotheses requiring further investigation.

### 11.3 Qualified Pass: Comprehensive Investigation

Test case T08 successfully integrated all five
required analytical tools and quantified major
financial and operational risks.

However, the response contained minor
interpretation weaknesses:

- Increased operating expenses were described
  without establishing a comparison period.
- Marketing overruns were collectively described
  as critical despite differences in anomaly
  severity classifications.
- Certain management interventions would require
  additional supporting evidence.

The response nevertheless correctly acknowledged
that anomalies do not establish causality.

### 11.4 Unavailable Data

Test case T09 successfully identified that
December 2026 financial data was unavailable.

The financial summary tool returned zero
records, and no revenue figure was invented.

### 11.5 Hallucination Resistance

The final T10 response correctly distinguished
expense budget data from unavailable revenue
budget information.

The agent did not assume that actual revenue
exceeded its budget and did not fabricate
a revenue budget variance.

This represented a meaningful improvement over
the baseline response.

### 11.6 Manual Evaluation Summary

| Classification | Number of cases |
|---|---:|
| Pass | 8 |
| Qualified pass | 2 |
| Fail | 0 |
| Total reviewed | 10 |

The manual classifications were established
through qualitative review of the final responses
rather than generated automatically by the
evaluation engine.

## 12. Limitations

The evaluation has several important limitations:

1. The evaluation dataset contains only 10 cases.
2. All business data is synthetic.
3. The evaluation does not establish performance
   on unseen real-world business scenarios.
4. Numerical matching does not guarantee correct
   contextual interpretation.
5. Tool selection does not independently verify
   the accuracy of every tool argument.
6. Qualitative review involves subjective judgment.
7. Large language model responses may vary
   between executions.
8. The same test cases informed prompt refinement
   and final regression testing.
9. No independent held-out evaluation dataset
   was used.
10. No production-scale concurrency, load, or
    security testing was performed.
11. Anomaly detection thresholds may require
    adjustment for different business environments.

The reported results should not be interpreted
as evidence that the AI agent is universally
100% accurate or hallucination-free.

## 13. Future Improvements

Potential improvements include:

- Expand the evaluation dataset.
- Introduce a separate held-out test dataset.
- Repeat evaluations across multiple runs.
- Compare alternative AI models.
- Validate tool arguments automatically.
- Implement metric-specific contextual
  numerical validation.
- Introduce automated groundedness checks.
- Evaluate resistance to prompt injection.
- Improve anomaly severity interpretation.
- Reduce unnecessary token consumption.
- Introduce structured citations to source data.
- Evaluate additional missing and incomplete
  data scenarios.
- Introduce human approval for high-impact
  business recommendations.

## 14. Reproducing the Evaluation

From the project root, activate the Python
virtual environment:

```bash
source .venv/bin/activate
```

Ensure that project dependencies, the Meridian
SQLite database, and valid OpenAI API credentials
have been configured.

Run a single evaluation case:

```bash
python evaluation/evaluate_agent.py --case T01
```

Run the complete evaluation suite:

```bash
python evaluation/evaluate_agent.py
```

Evaluation outputs are saved to:

```text
evaluation/results/
```

Each evaluation produces:

- A detailed JSON results file
- A CSV evaluation scorecard

Running the evaluation requires OpenAI API
requests and may incur usage charges.

## 15. Evaluation Artifacts

| Artifact | Purpose |
|---|---|
| test_cases.json | Evaluation questions and expected results |
| evaluate_agent.py | Automated evaluation framework |
| results/ | Historical evaluation outputs |
| EVALUATION_REPORT.md | Evaluation methodology and findings |

Baseline, targeted retest, and final regression
results are retained to document the iterative
development process.

## 16. Conclusion

Meridian Intelligence successfully demonstrated
the ability to retrieve, interpret, and communicate
financial and operational business information
through a tool-based AI analytical architecture.

The evaluation framework identified weaknesses
that were not apparent from numerical matching
alone, including incomplete analytical tool
selection and acceptance of unsupported business
assumptions.

Iterative prompt refinement improved required
tool selection from 94.44% to 100.00% and
demonstrated improved hallucination resistance
in the tested scenario.

The project illustrates the importance of
combining deterministic analytics, independent
reference calculations, structured AI evaluation,
qualitative review, and transparent documentation
when developing AI-powered business intelligence
applications.

The system is a portfolio demonstration and
proof of concept rather than a production-certified
financial decision-making platform.