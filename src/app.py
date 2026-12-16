
import json

import pandas as pd
import plotly.express as px
import streamlit as st

from analytics import (
    get_financial_summary,
    get_budget_variance,
    get_regional_performance,
    get_operational_metrics,
    get_product_performance
)

from anomaly_detection import detect_anomalies
from agent import run_agent, MODEL


# PAGE CONFIGURATION

st.set_page_config(
    page_title="Meridian Intelligence",
    page_icon="📊",
    layout="wide"
)


# SESSION STATE

if "history" not in st.session_state:
    st.session_state.history = []

if "input_tokens" not in st.session_state:
    st.session_state.input_tokens = 0

if "output_tokens" not in st.session_state:
    st.session_state.output_tokens = 0


# LOAD BUSINESS DATA

@st.cache_data
def load_data():

    return {
        "financial": get_financial_summary(),
        "budget": get_budget_variance(),
        "regional": get_regional_performance(),
        "operations": get_operational_metrics(),
        "products": get_product_performance(),
        "anomalies": detect_anomalies()
    }


data = load_data()

financial = data["financial"]
budget = data["budget"]
regional = data["regional"]
operations = data["operations"]
products = data["products"]
anomalies = data["anomalies"]


def money(value):

    sign = "-" if value < 0 else ""
    value = abs(value)

    if value >= 1_000_000:
        return f"{sign}${value / 1_000_000:,.2f}M"

    if value >= 1_000:
        return f"{sign}${value / 1_000:,.1f}K"

    return f"{sign}${value:,.2f}"


def render_execution_summary(item):

    tools = item.get("tool_history", [])
    usage = item.get("usage", {})

    successful = sum(
        "error" not in tool for tool in tools
    )

    failed = sum(
        "error" in tool for tool in tools
    )

    records = sum(
        tool.get("returned_records", 0)
        for tool in tools
        if "error" not in tool
    )

    st.markdown("#### Investigation Execution Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Successful Tools",
        successful,
        border=True
    )

    c2.metric(
        "Failed Tools",
        failed,
        border=True
    )

    c3.metric(
        "Records Retrieved",
        records,
        border=True
    )

    tool_names = {
        "get_financial_summary": "Financial Summary",
        "get_budget_variance": "Budget Variance Analysis",
        "get_regional_performance": "Regional Performance",
        "get_operational_metrics": "Operational Metrics",
        "get_product_performance": "Product Performance",
        "detect_anomalies": "Anomaly Detection"
    }

    for tool in tools:

        name = tool_names.get(
            tool.get("tool"),
            tool.get("tool", "Unknown Tool")
        )

        with st.container(border=True):

            if "error" in tool:
                st.markdown(f"🔴 **{name}**")
                st.error(str(tool["error"]))
            else:
                st.markdown(f"🟢 **{name}**")

            arguments = tool.get("arguments", {})

            if isinstance(arguments, str):
                try:
                    arguments = json.loads(arguments)
                except (ValueError, TypeError):
                    arguments = {}

            if not isinstance(arguments, dict):
                arguments = {}

            filters = [
                f"{key.replace('_', ' ').title()}: {value}"
                for key, value in arguments.items()
                if value is not None
            ]

            if filters:
                st.caption(" | ".join(filters))

            st.write(
                f"Records retrieved: "
                f"{tool.get('returned_records', 0):,}"
            )

            if tool.get("truncated", False):
                st.warning(
                    "Results were truncated by the tool's record limit."
                )

    if not tools:
        st.info("No analytical tools were executed.")

    st.caption(
        "Retrieved records may overlap across tool executions."
    )

    st.markdown("#### API Resource Usage")

    c1, c2 = st.columns(2)

    c1.metric(
        "Input Tokens",
        f"{usage.get('input_tokens', 0):,}"
    )

    c2.metric(
        "Output Tokens",
        f"{usage.get('output_tokens', 0):,}"
    )

    st.markdown("**Raw execution details**")

    st.json(tools, expanded=False)

    st.markdown("**Raw API usage**")

    st.json(usage, expanded=False)



# SIDEBAR

st.sidebar.title("Meridian Intelligence")

st.sidebar.caption(
    "AI Financial & Operations Analyst"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Executive Overview",
        "AI Analyst",
        "Risk Monitor",
        "Investigation History"
    ]
)

st.sidebar.divider()

months = sorted(
    financial["month"].unique(),
    reverse=True
)

selected_month = st.sidebar.selectbox(
    "Reporting month",
    months,
    format_func=lambda x: pd.to_datetime(
        x
    ).strftime("%B %Y")
)

st.sidebar.divider()

st.sidebar.subheader("System information")

st.sidebar.write(f"AI model: {MODEL}")

st.sidebar.caption(
    "Data coverage: Jan 2024 – Nov 2026"
)

st.sidebar.metric(
    "Session input tokens",
    f"{st.session_state.input_tokens:,}"
)

st.sidebar.metric(
    "Session output tokens",
    f"{st.session_state.output_tokens:,}"
)

st.sidebar.info(
    "Portfolio demonstration. Meridian Retail "
    "Group is fictional and all data is synthetic."
)


# PAGE 1: EXECUTIVE OVERVIEW

if page == "Executive Overview":

    st.title("Executive Overview")

    st.caption(
        pd.to_datetime(selected_month).strftime(
            "%B %Y"
        )
    )

    current = financial[
        financial["month"] == selected_month
    ].iloc[0]

    
    
    gross_margin = (
        current["gross_profit"] / current["revenue"] * 100
        if current["revenue"] != 0
        else None
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Revenue",
        money(current["revenue"]),
        delta=(
            f"{current['revenue_yoy_growth_pct']:.2f}% YoY"
            if pd.notna(current["revenue_yoy_growth_pct"])
            else "YoY unavailable"
        ),
        delta_color=(
            "normal"
            if pd.notna(current["revenue_yoy_growth_pct"])
            else "off"
        ),
        border=True,
        help=f"Exact revenue: ${current['revenue']:,.2f}"
    )

    c2.metric(
        "Gross Profit",
        money(current["gross_profit"]),
        delta=(
            f"{gross_margin:.2f}% gross margin"
            if gross_margin is not None
            else "Margin unavailable"
        ),
        delta_color="off",
        border=True,
        help=f"Exact gross profit: ${current['gross_profit']:,.2f}"
    )

    c3.metric(
        "Operating Profit",
        money(current["operating_profit"]),
        delta=(
            "Operating loss"
            if current["operating_profit"] < 0
            else "Break-even"
            if current["operating_profit"] == 0
            else "Operating profit"
        ),
        delta_color="off",
        border=True,
        help=f"Exact operating profit: ${current['operating_profit']:,.2f}"
    )

    c4.metric(
        "Operating Margin",
        f"{current['operating_margin_pct']:.2f}%",
        delta=(
            "Negative profitability"
            if current["operating_margin_pct"] < 0
            else "Break-even"
            if current["operating_margin_pct"] == 0
            else "Positive profitability"
        ),
        delta_color="off",
        border=True
    )

    st.divider()

    trend = (
        financial[
            financial["month"] <= selected_month
        ]
        .sort_values("month")
        .tail(12)
        .copy()
    )

   
    left, right = st.columns(2)

    with left:

        st.subheader("Revenue Trend")
        st.caption("Trailing 12 months")

        fig = px.line(
            trend,
            x="month",
            y="revenue",
            markers=True,
            color_discrete_sequence=["#0D9488"]
        )

        fig.update_traces(
            line=dict(width=3),
            marker=dict(size=7),
            hovertemplate="%{x|%b %Y}<br>Revenue: $%{y:,.2f}<extra></extra>"
        )

        fig.update_layout(
            height=320,
            margin=dict(l=10, r=10, t=15, b=10),
            xaxis_title=None,
            yaxis_title="Revenue",
            showlegend=False,
            plot_bgcolor="white",
            paper_bgcolor="white"
        )

        fig.update_xaxes(
            tickformat="%b %y",
            type="date",
            showgrid=False
        )

        fig.update_yaxes(
            tickprefix="$",
            tickformat="~s",
            gridcolor="#E2E8F0"
        )

        st.plotly_chart(fig)

    with right:

        st.subheader("Operating Profit Trend")
        st.caption("Trailing 12 months")

        fig = px.bar(
            trend,
            x="month",
            y="operating_profit"
        )

        fig.update_traces(
            marker_color=[
                "#0D9488" if value >= 0 else "#DC2626"
                for value in trend["operating_profit"]
            ],
            hovertemplate="%{x|%b %Y}<br>Operating profit: $%{y:,.2f}<extra></extra>"
        )

        fig.update_layout(
            height=320,
            margin=dict(l=10, r=10, t=15, b=10),
            xaxis_title=None,
            yaxis_title="Operating Profit",
            showlegend=False,
            plot_bgcolor="white",
            paper_bgcolor="white"
        )

        fig.update_xaxes(
            tickformat="%b %y",
            type="date",
            showgrid=False
        )

        fig.update_yaxes(
            tickprefix="$",
            tickformat="~s",
            gridcolor="#E2E8F0",
            zeroline=True,
            zerolinecolor="#64748B"
        )

        st.plotly_chart(fig)


    
    left, right = st.columns(2)

    with left:

        st.subheader("Regional Performance")
        st.caption("Operating profit by region")

        region_data = regional[
            regional["month"] == selected_month
        ].sort_values("operating_profit", ascending=False)

        fig = px.bar(
            region_data,
            x="region",
            y="operating_profit"
        )

        fig.update_traces(
            marker_color=[
                "#0D9488" if value >= 0 else "#DC2626"
                for value in region_data["operating_profit"]
            ],
            hovertemplate="%{x}<br>Operating profit: $%{y:,.2f}<extra></extra>"
        )

        fig.update_layout(
            height=320,
            margin=dict(l=10, r=10, t=15, b=10),
            xaxis_title=None,
            yaxis_title="Operating Profit",
            showlegend=False,
            plot_bgcolor="white",
            paper_bgcolor="white"
        )

        fig.update_yaxes(
            tickprefix="$",
            tickformat="~s",
            gridcolor="#E2E8F0",
            zeroline=True,
            zerolinecolor="#64748B"
        )

        st.plotly_chart(fig)

    with right:

        st.subheader("Product Revenue")
        st.caption("Revenue by product category")

        product_data = products[
            products["month"] == selected_month
        ].sort_values("revenue")

        fig = px.bar(
            product_data,
            x="revenue",
            y="product_category",
            orientation="h",
            color_discrete_sequence=["#0D9488"]
        )

        fig.update_traces(
            text=[
                money(value)
                for value in product_data["revenue"]
            ],
            textposition="inside",
            textfont_color="white",
            hovertemplate="%{y}<br>Revenue: $%{x:,.2f}<extra></extra>"
        )

        fig.update_layout(
            height=320,
            margin=dict(l=10, r=10, t=15, b=10),
            xaxis_title="Revenue",
            yaxis_title=None,
            showlegend=False,
            plot_bgcolor="white",
            paper_bgcolor="white"
        )

        fig.update_xaxes(
            tickprefix="$",
            tickformat="~s",
            gridcolor="#E2E8F0"
        )

        st.plotly_chart(fig)

    st.subheader("Department Budget Performance")
    st.caption("Actual expenditure versus approved budget")

    dept = (
        budget[
            budget["month"] == selected_month
        ]
        .groupby("department", as_index=False)[
            [
                "actual_expenses",
                "budgeted_expenses"
            ]
        ]
        .sum()
    )

    dept["variance"] = (
        dept["actual_expenses"]
        - dept["budgeted_expenses"]
    ).round(2)

    chart_data = dept.rename(
        columns={
            "actual_expenses": "Actual Expenses",
            "budgeted_expenses": "Budgeted Expenses"
        }
    )

    fig = px.bar(
        chart_data,
        x="department",
        y=["Actual Expenses", "Budgeted Expenses"],
        barmode="group",
        color_discrete_sequence=[
            "#142B45",
            "#CBD5E1"
        ]
    )

    fig.update_traces(
        hovertemplate="%{x}<br>$%{y:,.2f}"
    )

    fig.update_layout(
        height=340,
        margin=dict(l=10, r=10, t=15, b=10),
        xaxis_title=None,
        yaxis_title="Expenses",
        legend_title_text="",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        plot_bgcolor="white",
        paper_bgcolor="white"
    )

    fig.update_yaxes(
        tickprefix="$",
        tickformat="~s",
        gridcolor="#E2E8F0"
    )

    st.plotly_chart(fig)


    st.subheader("Current Month Alerts")

    current_alerts = anomalies[
        anomalies["month"] == selected_month
    ]

    st.dataframe(
        current_alerts,
        width="stretch",
        hide_index=True
    )


# PAGE 2: AI ANALYST

elif page == "AI Analyst":

    st.title("AI Financial Analyst")

    st.caption(
        "Ask business questions and receive "
        "data-grounded investigations."
    )

    st.info(
        "Example: Investigate unusual IT spending "
        "during 2026 and quantify its financial impact."
    )

    st.caption(
        "Each question is an independent investigation. "
        "Include the reporting period in your question."
    )

    for index, item in enumerate(
        st.session_state.history
    ):

        with st.chat_message("user"):
            st.write(item["question"])

        with st.chat_message("assistant"):

            st.markdown(item["answer"].replace("$", r"\$"))

            with st.expander("Tool execution details"):
                render_execution_summary(item)

            st.download_button(
                "Download report",
                data=item["answer"],
                file_name=f"report_{index + 1}.md",
                mime="text/markdown",
                key=f"report_{index}"
            )

    question = st.chat_input(
        "Ask a business question...",
        max_chars=2000
    )

    if question:

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            try:

                with st.spinner(
                    "Investigating business data..."
                ):

                    result = run_agent(
                        question,
                        verbose=False
                    )

                result["question"] = question

                st.session_state.history.append(
                    result
                )

                st.session_state.input_tokens += (
                    result["usage"]["input_tokens"]
                )

                st.session_state.output_tokens += (
                    result["usage"]["output_tokens"]
                )

                st.rerun()

            except Exception:

                st.error(
                    "Investigation failed. Check your "
                    "API configuration, credits and "
                    "network connection."
                )


# PAGE 3: RISK MONITOR


elif page == "Risk Monitor":

    st.title("Business Risk Monitor")

    st.caption(
        "Financial, operational and statistical alerts"
    )

    alerts = anomalies[
        anomalies["month"] == selected_month
    ].copy()

    total_alerts = len(alerts)

    critical_count = int(
        (alerts["severity"] == "Critical").sum()
    )

    warning_count = int(
        (alerts["severity"] == "Warning").sum()
    )

    st.caption(
        "Company-wide alert summary | "
        + pd.to_datetime(selected_month).strftime("%B %Y")
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Alerts",
        total_alerts,
        border=True
    )

    c2.metric(
        "Critical Alerts",
        critical_count,
        border=True
    )

    c3.metric(
        "Warnings",
        warning_count,
        border=True
    )

    st.divider()

    st.subheader("Filter Alerts")

    left, right = st.columns(2)

    severity = left.selectbox(
        "Severity",
        ["All", "Critical", "Warning"]
    )

    region = right.selectbox(
        "Region",
        ["All", "North", "South", "East", "West"]
    )

    if severity != "All":
        alerts = alerts[
            alerts["severity"] == severity
        ]

    if region != "All":
        alerts = alerts[
            alerts["region"] == region
        ]

    alerts = alerts.copy()

    st.markdown(
        f"**Showing {len(alerts)} of {total_alerts} alerts**"
    )

    if alerts.empty:

        st.info(
            "No alerts match the selected filters."
        )

    else:

        st.subheader("Alerts by Region")

        chart_data = (
            alerts.groupby(
                ["region", "severity"]
            )
            .size()
            .reset_index(name="count")
        )

        fig = px.bar(
            chart_data,
            x="region",
            y="count",
            color="severity",
            barmode="stack",
            text="count",
            color_discrete_map={
                "Critical": "#DC2626",
                "Warning": "#D97706"
            },
            category_orders={
                "severity": ["Critical", "Warning"]
            }
        )

        fig.update_traces(
            textposition="inside",
            textfont_color="white",
            hovertemplate="%{x}<br>Alerts: %{y}"
        )

        fig.update_layout(
            height=300,
            margin=dict(l=10, r=10, t=15, b=10),
            xaxis_title=None,
            yaxis_title="Number of Alerts",
            legend_title_text="",
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            ),
            plot_bgcolor="white",
            paper_bgcolor="white"
        )

        fig.update_yaxes(
            dtick=1,
            rangemode="tozero",
            gridcolor="#E2E8F0"
        )

        st.plotly_chart(fig)

        st.subheader("Alert Details")

        display_alerts = alerts.copy()

        display_alerts["month"] = pd.to_datetime(
            display_alerts["month"]
        ).dt.strftime("%b %Y")

        display_alerts = display_alerts.rename(
            columns={
                "month": "Month",
                "category": "Category",
                "region": "Region",
                "entity": "Entity",
                "metric": "Metric",
                "value": "Value",
                "threshold": "Threshold",
                "severity": "Severity",
                "description": "Description"
            }
        )

        def highlight_severity(value):

            if value == "Critical":
                return (
                    "color: #B91C1C;"
                    "background-color: #FEE2E2;"
                    "font-weight: bold;"
                )

            if value == "Warning":
                return (
                    "color: #92400E;"
                    "background-color: #FEF3C7;"
                    "font-weight: bold;"
                )

            return ""

        styled_alerts = (
            display_alerts.style
            .map(
                highlight_severity,
                subset=["Severity"]
            )
            .format({
                "Value": "{:.2f}",
                "Threshold": "{:.2f}"
            })
        )

        st.dataframe(
            styled_alerts,
            width="stretch",
            hide_index=True
        )

        st.caption(
            "Multiple alerts may refer to the same "
            "underlying business issue."
        )

    st.download_button(
        "Download alerts",
        data=alerts.to_csv(index=False),
        file_name="risk_alerts.csv",
        mime="text/csv"
    )

# PAGE 4: INVESTIGATION HISTORY

elif page == "Investigation History":

    st.title("Investigation History")

    history = st.session_state.history

    if not history:

        st.info(
            "No investigations have been completed "
            "during this session."
        )

    else:

        for index, item in enumerate(
            reversed(history)
        ):

            with st.expander(
                item["question"]
            ):

                st.markdown(item["answer"].replace("$", r"\$"))

                render_execution_summary(item)

        st.download_button(
            "Export investigation history",
            data=json.dumps(
                history, indent=2
            ),
            file_name="investigation_history.json",
            mime="application/json"
        )

        if st.button("Clear investigation history"):

            st.session_state.history = []
            st.rerun()
