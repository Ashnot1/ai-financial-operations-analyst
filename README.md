# Meridian Intelligence

### AI-Powered Financial & Operational Intelligence Platform

Meridian Intelligence is an end-to-end business intelligence
application that combines financial analytics, operational
performance monitoring, anomaly detection, tool-based AI
investigations, and automated executive reporting.

The platform enables business leaders to investigate financial
and operational performance using natural language, identify
business risks, and generate actionable management insights
from structured enterprise data.

> **Data disclosure:** Meridian Retail Group is a fictional
> company. All financial and operational data used in this
> project is synthetic.

---

## Business Problem

Organizations collect substantial amounts of financial and
operational data but often face challenges converting that
information into timely, actionable business insights.

Traditional reporting processes can require analysts to
manually:

- Retrieve information from multiple datasets.
- Calculate financial and operational KPIs.
- Investigate budget overruns.
- Identify unusual performance patterns.
- Compare regional business performance.
- Prepare recurring management reports.
- Communicate findings to decision-makers.

Meridian Intelligence demonstrates how deterministic business
analytics, generative AI, and workflow automation can be
combined to support these responsibilities.

## Project Objectives

- Build a centralized financial and operational database.
- Develop reusable business analytics functions.
- Identify business risks through anomaly detection.
- Enable natural language business investigations.
- Generate evidence-based management recommendations.
- Automate recurring executive reporting.
- Evaluate AI accuracy, reliability, and tool selection.
- Implement safeguards against unsupported conclusions.

## Key Features

### Financial Intelligence

- Revenue and cost of goods sold analysis
- Gross profit and gross margin
- Operating profit and operating margin
- Month-over-month revenue growth
- Year-over-year revenue growth
- Regional financial performance

### Budget Intelligence

- Actual versus budgeted expenses
- Dollar and percentage budget variances
- Department-level spending analysis
- Regional budget comparisons
- Budget overrun identification

### Operational Intelligence

- Order volume monitoring
- Average fulfillment time
- Customer return rates
- Regional operational comparisons
- Operational performance deterioration

### Business Anomaly Detection

The system combines predefined business thresholds
and statistical anomaly detection to identify unusual
financial and operational conditions.

Examples include:

- Significant budget overruns
- Declining revenue
- Declining order volume
- Elevated customer return rates
- Increased fulfillment times
- Unusual expense variances

### AI Business Analyst

A tool-based AI agent allows users to investigate
business performance through natural language questions.

The agent selects relevant analytical tools, retrieves
structured results, interprets business metrics, and
generates management-oriented responses.

Example questions:

- What was total revenue in November 2026?
- Which region generated the highest revenue?
- Why should management investigate the West region?
- Investigate unusual IT spending in October 2026.
- Identify the largest Marketing budget overruns.
- Conduct a comprehensive financial and operational
  risk investigation.

The agent is designed to interpret precomputed metrics
rather than independently invent financial calculations.

### Automated Executive Reporting

An n8n workflow orchestrates the generation of
executive briefings.

Automation capabilities include:

- Manual and scheduled execution
- Dynamic reporting month selection
- Monthly data availability validation
- Python script execution
- AI-generated executive briefings
- Structured execution results
- JSON execution logs
- API token usage tracking
- Error handling
- Graceful skipping of unavailable reporting periods

The workflow is configured for monthly execution
on the first day of each month at 8:00 AM
America/Chicago time.

Scheduled execution requires an active workflow
and a running n8n instance.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and application development |
| SQL | Database queries and reference calculations |
| SQLite | Structured business data storage |
| Pandas | Data manipulation and analytics |
| NumPy | Numerical processing |
| OpenAI API | AI agent integration |
| GPT-4.1 mini | Natural language business analysis |
| Streamlit | Interactive application interface |
| Plotly | Business data visualization |
| n8n | Workflow automation |
| JavaScript | Workflow result processing |
| JSON | Structured configuration and execution logs |
| Markdown | Executive reports and documentation |
| Git and GitHub | Version control and project delivery |


## System Architecture

```mermaid
flowchart TD
    A[Synthetic Business Data] --> B[SQLite Database]
    B --> C[Financial and Operational Analytics]
    B --> D[Anomaly Detection Engine]
    C --> E[Analytical Tools]
    D --> E
    E <--> F[AI Business Analyst]
    G[Streamlit Application] <--> F
    C --> G
    D --> G
    H[Manual or Scheduled n8n Trigger] --> I[Reporting Configuration]
    I --> J[Monthly Data Validation]
    B --> J
    J -->|Data available| K[Automated Report Script]
    J -->|Data unavailable| L[Skip Report]
    K <--> F
    K --> M[Executive Briefing]
    K --> N[JSON Execution Log]
    M --> O[Workflow Result Processing]
    N --> O
    L --> O
    P[Evaluation Framework] <--> F
    B --> Q[Independent SQL Reference Values]
    Q --> P
```
## Application Demonstration
## Sample Executive Briefing

The automated reporting workflow generates management-ready executive briefings containing financial performance analysis, budget variances, regional comparisons, operational risks, anomaly investigations, and recommended management actions.

[View the November 2026 Executive Briefing](reports/samples/november_2026_executive_briefing.md)

The sample briefing was generated through the n8n automation workflow using the project's analytical tools and synthetic business database.

## Sample Executive Briefing

The automated reporting workflow generates management-ready executive briefings containing financial performance analysis, budget variances, regional comparisons, operational risks, anomaly investigations, and recommended management actions.

[View the November 2026 Executive Briefing](reports/samples/november_2026_executive_briefing.md)

The sample briefing was generated through the n8n automation workflow using the project's analytical tools and synthetic business database.
### Executive Overview

Interactive financial and operational performance dashboard featuring executive KPIs, historical trends, regional comparisons, and profitability analysis.

![Executive Overview](docs/screenshots/executive_overview.png)

### AI Financial Analyst

Natural language business investigations powered by GPT-4.1 mini and structured analytical tools, delivering data-grounded findings, business risks, and management recommendations.

![AI Financial Analyst](docs/screenshots/ai_investigation.png)

### Business Risk Monitor

Automated financial, operational, and statistical anomaly detection with severity classifications and interactive regional filters.

![Business Risk Monitor](docs/screenshots/risk_monitor.png)

### Investigation History

Session-level investigation history with export functionality, supporting analytical traceability and review.

![Investigation History](docs/screenshots/investigation_history.png)

### Automated Executive Reporting

Self-hosted n8n workflow supporting manual execution and configurable monthly scheduling, dynamic reporting periods, data availability validation, error handling, and structured execution results.

![n8n Workflow](docs/screenshots/n8n_workflow.png)


```mermaid
flowchart TD
    A[Synthetic Business Data] --> B[SQLite Database]
    B --> C[Financial and Operational Analytics]
    B --> D[Anomaly Detection Engine]
    C --> E[Analytical Tools]
    D --> E
    E <--> F[AI Business Analyst]
    G[Streamlit Application] <--> F
    C --> G
    D --> G
    H[Manual or Scheduled n8n Trigger] --> I[Reporting Configuration]
    I --> J[Monthly Data Validation]
    B --> J
    J -->|Data available| K[Automated Report Script]
    J -->|Data unavailable| L[Skip Report]
    K <--> F
    K --> M[Executive Briefing]
    K --> N[JSON Execution Log]
    M --> O[Workflow Result Processing]
    N --> O
    L --> O
    P[Evaluation Framework] <--> F
    B --> Q[Independent SQL Reference Values]
    Q --> P
```

The architecture separates numerical business
calculations from AI-generated interpretation.

Financial and operational metrics are calculated
through deterministic analytical functions. The AI
agent retrieves those results through defined tools
and translates them into business findings.

## Dataset

The project uses synthetic enterprise data spanning
January 2024 through November 2026.

The fictional organization operates across four
geographical regions:

- North
- South
- East
- West

The dataset contains financial, budgetary,
departmental, and operational information.

| Dataset | Description |
|---|---|
| revenue.csv | Revenue and cost of goods sold |
| expenses.csv | Actual departmental expenses |
| budgets.csv | Budgeted departmental expenses |
| operations.csv | Orders, fulfillment times, and returns |
| departments.csv | Department reference information |
| anomalies.csv | Detected business anomalies |

The structured datasets are stored in SQLite
to support reproducible business investigations.

## Example Business Findings

### November 2026 Financial Performance

| Metric | Result |
|---|---:|
| Revenue | $1,339,124.44 |
| Gross profit | $757,772.97 |
| Operating expenses | $835,470.36 |
| Operating profit | -$77,697.39 |
| Operating margin | -5.80% |
| Year-over-year revenue growth | 0.58% |

Despite positive year-over-year revenue growth,
operating expenses exceeded gross profit,
resulting in an operating loss.

### Regional Revenue Performance

| Region | Revenue |
|---|---:|
| East | $394,307.39 |
| North | $373,085.53 |
| South | $326,830.79 |
| West | $244,900.73 |

The West region generated the lowest revenue
during the reporting period.

### West Region Operational Risks

| Metric | Result |
|---|---:|
| Order volume | 1,971 |
| Average fulfillment time | 4.08 days |
| Returned orders | 182 |
| Customer return rate | 9.23% |

The West region experienced the longest average
fulfillment time and highest customer return rate
among the four regions.

These observations support further investigation
but do not independently establish causality.

### Marketing Budget Overruns

| Region | Budget overrun |
|---|---:|
| East | 41.38% |
| South | 36.46% |
| West | 30.80% |
| North | 25.65% |

Marketing expenditures exceeded budget across
all four regions.

### North Region IT Spending Anomaly

In October 2026, North region IT expenses
exceeded budget by $25,203.23, representing
a 100.70% unfavorable budget variance.

The system identified this unusual expenditure
as a condition requiring management investigation.

## AI Agent Evaluation

A custom Python evaluation framework was developed
to assess the AI agent against 10 structured
business questions.

Independent SQL calculations were used to establish
numerical reference values.

Evaluation dimensions included:

- Numerical value matching
- Analytical tool selection
- Tool efficiency
- Execution reliability
- Business reasoning
- Missing data handling
- Hallucination resistance
- API token consumption
- Execution time

### Evaluation Results

| Metric | Baseline | Refined |
|---|---:|---:|
| Completed cases | 10/10 | 10/10 |
| Execution errors | 0 | 0 |
| Preliminary value matching | 100% | 100% |
| Required tool selection | 94.44% | 100% |
| Tool efficiency pass rate | 100% | 100% |
| Total tokens | 41,982 | 47,843 |
| Total execution time | 63.24s | 65.01s |

The final qualitative evaluation consisted of:

- 8 unqualified passes
- 2 qualified passes
- 0 failures

Numerical value matching applied to eight cases.
Required tool selection applied to nine cases.
Tool efficiency applied to all ten cases.

### Iterative AI Improvement

The baseline evaluation identified two weaknesses:

1. Incomplete analytical tool selection during
   anomaly investigations.
2. Acceptance of an unsupported assumption about
   budgeted revenue.

The agent's system instructions were refined
to improve investigation completeness and
resistance to unsupported business assumptions.

A subsequent regression evaluation demonstrated
improved required tool selection while maintaining
preliminary numerical performance.

The refined agent consumed approximately 14%
more tokens, illustrating a trade-off between
stronger investigation instructions and
resource consumption.

These results apply only to the defined
evaluation dataset and do not establish
universal AI accuracy.

For the complete evaluation methodology,
results, and limitations, see:

[AI Agent Evaluation Report](evaluation/EVALUATION_REPORT.md)

## Repository Structure

```text
ai-financial-operations-analyst/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│   └── meridian.db
│
├── docs/
│   └── screenshots/
│
├── evaluation/
│   ├── results/
│   ├── evaluate_agent.py
│   ├── test_cases.json
│   └── EVALUATION_REPORT.md
│
├── reports/
│
├── src/
│   ├── generate_data.py
│   ├── create_database.py
│   ├── analytics.py
│   ├── anomaly_detection.py
│   ├── agent_tools.py
│   ├── agent.py
│   ├── app.py
│   ├── automated_report.py
│   └── test_api.py
│
├── workflows/
│   └── automated_executive_briefing.json
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Obtain the repository

Clone or download the repository and navigate
to the project root.

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

Verify dependency consistency:

```bash
python -m pip check
```

### 4. Configure the OpenAI API key

Copy the environment template:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Open the newly created `.env` file and
replace the placeholder with your own
OpenAI API key.

```dotenv
OPENAI_API_KEY=your_openai_api_key_here
```

Never commit API keys or private credentials
to version control.

## Run the Application

From the project root, with the virtual
environment activated:

```bash
streamlit run src/app.py
```

Open the local application URL displayed
in the terminal.

AI investigations require valid OpenAI API
credentials and may incur usage charges.

## Generate an Executive Briefing

To generate a report for November 2026:

```bash
python src/automated_report.py --month 2026-11
```

Generated reports and execution logs are
stored locally in:

```text
reports/automated/
```

To test an unavailable reporting period:

```bash
python src/automated_report.py --month 2026-12
```

The current synthetic dataset ends in
November 2026.

The unavailable reporting period should
produce a skipped status without invoking
the AI agent.

## Run the AI Evaluation

Execute an individual evaluation case:

```bash
python evaluation/evaluate_agent.py --case T01
```

Execute the complete evaluation suite:

```bash
python evaluation/evaluate_agent.py
```

Results are exported as JSON and CSV files
within:

```text
evaluation/results/
```

Evaluation executions use the OpenAI API
and may incur usage charges.

## n8n Workflow Automation

The exported workflow is located at:

[Automated Executive Briefing Workflow](workflows/automated_executive_briefing.json)

The workflow was developed and tested using
a locally hosted n8n 1.x instance.

To reproduce the automation:

1. Install a compatible Node.js and n8n version.
2. Start a local n8n instance.
3. Import the exported workflow JSON.
4. Update the Execute Command node to match
   your local project directory and Python
   virtual environment.
5. Confirm that the required environment
   variables are available.
6. Test the workflow manually.
7. Activate scheduled execution only when
   appropriate.

The Execute Command node runs trusted local
Python code. Review the workflow before
executing it.

The workflow is distributed in an inactive
state to prevent unintended scheduled
executions or API charges.

The tested n8n 1.x configuration is retained
for reproducibility. Newer versions may
require workflow migration or additional
configuration.

## Tested Development Environment

| Component | Version |
|---|---|
| Operating system | macOS |
| Python | 3.9.6 |
| Node.js | 22.24.0 |
| npm | 10.9.9 |
| n8n | 1.123.109 |
| SQLite CLI | 3.51.0 |
| Streamlit | 1.50.0 |
| OpenAI Python SDK | 2.48.0 |
| Pandas | 2.3.3 |
| NumPy | 2.0.2 |
| Plotly | 7.1.0 |
| AI model | GPT-4.1 mini |

These versions describe the tested local
development environment rather than minimum
supported versions.

The application and automation workflow have
not been independently verified on every
operating system.

## Business Value

Meridian Intelligence demonstrates how AI can
support business analysts and management teams
by reducing repetitive analytical work and
improving access to structured business insights.

Potential organizational benefits include:

- Faster financial investigations
- More consistent KPI reporting
- Earlier identification of business risks
- Reduced manual report preparation
- Improved visibility into budget variances
- More accessible business intelligence
- Transparent AI evaluation and auditability

These benefits represent intended use cases.
Actual time savings and financial impact
have not been measured in a real organization.

## Limitations

- All business data is synthetic.
- The system is a portfolio proof of concept.
- The evaluation dataset contains only 10 cases.
- No independent held-out evaluation was performed.
- AI responses may vary between executions.
- Numerical matching alone does not establish
  complete answer accuracy.
- Anomalies do not establish causality.
- Data availability validation does not guarantee
  complete data quality or integrity.
- Automated reports require a running n8n instance
  for scheduled execution.
- Production-scale security, performance,
  and concurrency testing were not performed.

Human review remains necessary before using
AI-generated recommendations for consequential
business decisions.

## Future Enhancements

- Real-world enterprise data integration
- Automated data ingestion pipelines
- Data completeness and quality validation
- Expanded held-out AI evaluation datasets
- Automated contextual accuracy assessment
- Role-based access control
- Cloud deployment
- Notification and report distribution workflows
- Advanced financial forecasting
- Additional anomaly detection methods
- Human approval workflows

## Skills Demonstrated

- Business requirements analysis
- Financial and operational analytics
- SQL and relational database development
- KPI design and interpretation
- Budget variance analysis
- Statistical anomaly detection
- Python programming
- AI agent development
- LLM tool integration
- Prompt engineering
- AI evaluation and regression testing
- Interactive application development
- Workflow automation
- Executive communication
- Technical documentation
- Data governance and risk awareness

## Author

**Ashton Mathew**

MBA Candidate — University of Dallas

BBA in Information Technology & Systems —
The University of Texas at Dallas

Developed as a business analytics and
artificial intelligence portfolio project.