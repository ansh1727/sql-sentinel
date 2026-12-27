import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="SQL Sentinel",
    page_icon="🛡️",
    layout="wide"
)

DATA = Path(__file__).parent / "data"

@st.cache_data
def load(name):
    return pd.read_csv(DATA / f"day_14_{name}.csv")

st.title("🛡️ SQL Sentinel")
st.caption("SQL Performance, Reliability and Governance Platform")

source = st.sidebar.selectbox(
    "Data Source", ["All", "Measured", "Synthetic"]
)

def filtered(name):
    df = load(name)
    if source != "All" and "data_source" in df.columns:
        df = df[df["data_source"] == source]
    return df

def chart(df, x, y, title, color=None):
    fig = px.bar(df, x=x, y=y, color=color, title=title, barmode="group")
    fig.update_xaxes(type="category")
    st.plotly_chart(fig)

def table(df):
    st.dataframe(df, width="stretch", hide_index=True)

daily = filtered("daily_query_performance")
health = filtered("database_health_metrics")
workload = filtered("workload_summary")
governance = filtered("governance_summary")
anomaly = filtered("anomaly_summary")
optimization = load("optimization_summary")
pipeline = load("pipeline_health_summary")

tabs = st.tabs([
    "Overview", "Performance", "Governance",
    "Anomalies", "Optimization", "Pipeline"
])

# 1. OVERVIEW
with tabs[0]:
    total = daily["total_queries"].sum()
    success = daily["successful_queries"].sum()
    rate = success / total * 100 if total else 0

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Total Queries", f"{total:,}")
    c2.metric("Success Rate", f"{rate:.2f}%")
    c3.metric("Slow Queries", int(daily["slow_queries"].sum()))
    c4.metric("Failed Queries", int(daily["failed_queries"].sum()))
    c5.metric("Anomalies", int(anomaly["anomaly_count"].sum()))

    left, right = st.columns(2)

    with left:
        chart(daily, "query_date", "total_queries",
              "Query Volume", "data_source")

    with right:
        chart(health, "query_date", "health_score",
              "Database Health Score", "data_source")

    st.subheader("Database Health Report")
    table(health[[
        "query_date", "database_name", "data_source",
        "health_score", "health_coverage", "health_status"
    ]])

# 2. PERFORMANCE
with tabs[1]:
    left, right = st.columns(2)

    with left:
        chart(daily, "query_date", "avg_ms",
              "Average Duration (ms)", "data_source")

    with right:
        chart(daily, "query_date", "p95_ms",
              "P95 Duration (ms)", "data_source")

    summary = workload.groupby(
        ["query_type", "data_source"], as_index=False
    )["executions"].sum()

    chart(summary, "query_type", "executions",
          "SQL Workload Distribution", "data_source")

    st.subheader("Workload Analysis")
    table(workload.sort_values("avg_ms", ascending=False))

# 3. GOVERNANCE
with tabs[2]:
    c1, c2 = st.columns(2)

    c1.metric("Risky Queries", int(health["risky_queries"].sum()))
    c2.metric("Critical Queries", int(health["critical_queries"].sum()))

    severity = governance.groupby(
        ["severity", "data_source"], as_index=False
    )["total_queries"].sum()

    chart(severity, "severity", "total_queries",
          "Governance Severity Distribution", "data_source")

    st.subheader("Governance Report")
    table(governance)

# 4. ANOMALIES
with tabs[3]:
    evaluated = anomaly["evaluated_queries"].sum()
    detected = anomaly["anomaly_count"].sum()
    rate = detected / evaluated * 100 if evaluated else None

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Evaluated Queries", int(evaluated))
    c2.metric("Detected Anomalies", int(detected))
    c3.metric("Critical Anomalies", int(anomaly["critical_anomalies"].sum()))
    c4.metric("Anomaly Rate", f"{rate:.2f}%" if rate is not None else "N/A")

    chart(anomaly, "query_date", "anomaly_count",
          "Detected Anomalies", "data_source")

    st.subheader("Anomaly Detection Report")
    table(anomaly)

# 5. OPTIMIZATION
with tabs[4]:
    st.caption("Optimization snapshot — independent of source filter")

    c1, c2, c3 = st.columns(3)

    c1.metric("Recommendations", int(optimization["recommendations"].sum()))
    c2.metric("Validation Tests", int(optimization["validation_tests"].sum()))
    c3.metric("Passed Tests", int(optimization["passed_tests"].sum()))

    chart(optimization, "rule_id", "recommendations",
          "SQL Optimization Recommendations", "optimization_status")

    st.subheader("Optimization Results")
    table(optimization)

# 6. PIPELINE
with tabs[5]:
    st.caption("Pipeline snapshots — independent of source filter")

    c1, c2, c3 = st.columns(3)

    c1.metric("Processed Records", int(pipeline["processed_records"].sum()))
    c2.metric("Clean Records", int(pipeline["clean_records"].sum()))
    c3.metric("Rejected Records", int(pipeline["rejected_records"].sum()))

    chart(pipeline, "batch_id", "quality_score",
          "Pipeline Data Quality")

    table(pipeline)

    st.subheader("Kafka and Spark Streaming Benchmark")

    benchmark = pd.read_csv(
        DATA / "day_17_18_streaming_benchmark.csv"
    )

    chart(benchmark, "configuration", "avg_latency_sec",
          "Streaming Latency (seconds)", "configuration")

    table(benchmark)

    st.caption("Small-scale experimental benchmark, not a production SLA.")

st.divider()
st.caption("SQL Sentinel | Databricks Gold and streaming benchmark snapshots")
