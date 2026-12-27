import pandas as pd
from pathlib import Path
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dashboard/data"

daily = pd.read_csv(DATA / "day_14_daily_query_performance.csv")
anomaly = pd.read_csv(DATA / "day_14_anomaly_summary.csv")
health = pd.read_csv(DATA / "day_14_database_health_metrics.csv")


def test_query_count():
    assert daily["total_queries"].sum() > 0


def test_query_status():
    assert (
        daily["successful_queries"]
        + daily["failed_queries"]
        + daily["cancelled_queries"]
        == daily["total_queries"]
    ).all()


def test_duration():
    assert daily["avg_ms"].ge(0).all()


def test_anomalies():
    assert (
        anomaly["anomaly_count"]
        <= anomaly["evaluated_queries"]
    ).all()


def test_health_score():
    assert health["health_score"].between(0, 100).all()


def test_data_source():
    assert daily["data_source"].isin(
        ["Measured", "Synthetic"]
    ).all()


def test_dashboard():
    app = AppTest.from_file(
        str(ROOT / "dashboard/app.py"),
        default_timeout=30
    ).run()

    assert not app.exception
    assert len(app.tabs) == 6


def test_dashboard_filter():
    app = AppTest.from_file(
        str(ROOT / "dashboard/app.py"),
        default_timeout=30
    ).run()

    app.sidebar.selectbox[0].set_value("Measured").run()

    assert not app.exception

    expected = daily.loc[
        daily["data_source"] == "Measured",
        "total_queries"
    ].sum()

    assert app.metric[0].value == f"{expected:,}"
