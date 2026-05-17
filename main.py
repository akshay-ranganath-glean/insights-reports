import streamlit as st
import os
from dotenv import load_dotenv
from glean.api_client import Glean, models
load_dotenv()
from datetime import datetime, timedelta, date
import pandas as pd
import plotly.express as px

st.title("Glean Insights")

METRIC_LABELS = {
    "searchMonthlyActiveUserTimeseries":    ("Search Monthly Active Users",    "Monthly Active Users"),
    "searchWeeklyActiveUserTimeseries":     ("Search Weekly Active Users",     "Weekly Active Users"),
    "searchDailyActiveUserTimeseries":      ("Search Daily Active Users",      "Daily Active Users"),
    "agentsMonthlyActiveUserTimeseries":    ("Agents Monthly Active Users",    "Monthly Active Users"),
    "agentsWeeklyActiveUserTimeseries":     ("Agents Weekly Active Users",     "Weekly Active Users"),
    "agentsDailyActiveUserTimeseries":      ("Agents Daily Active Users",      "Daily Active Users"),
    "monthlyActiveUserTimeseries":          ("Overall Monthly Active Users",   "Monthly Active Users"),
    "weeklyActiveUserTimeseries":           ("Overall Weekly Active Users",    "Weekly Active Users"),
    "dailyActiveUserTimeseries":            ("Overall Daily Active Users",     "Daily Active Users"),
    "assistantMonthlyActiveUserTimeseries": ("Assistant Monthly Active Users", "Monthly Active Users"),
    "assistantWeeklyActiveUserTimeseries":  ("Assistant Weekly Active Users",  "Weekly Active Users"),
    "assistantDailyActiveUserTimeseries":   ("Assistant Daily Active Users",   "Daily Active Users"),
    "searchesTimeseries":                   ("Searches Over Time",             "Searches"),
    "assistantInteractionsTimeseries":      ("Assistant Interactions",         "Interactions"),
    "agentRunsTimeseries":                  ("Agent Runs",                     "Runs"),
}


def get_insights(start_date: date, end_date: date) -> dict:
    api_token = os.getenv("GLEAN_API_TOKEN")
    server_url = os.getenv("GLEAN_SERVER_URL")

    day_range = models.Period(
        start=models.TimePoint(epoch_seconds=int(datetime.combine(start_date, datetime.min.time()).timestamp())),
        end=models.TimePoint(epoch_seconds=int(datetime.combine(end_date, datetime.min.time()).timestamp()))
    )

    overview_request = models.InsightsOverviewRequest(day_range=day_range)

    with Glean(api_token=api_token, server_url=server_url, timeout_ms=120000) as glean:
        response = glean.client.insights.retrieve(overview_request=overview_request)
    return response.overview_response.model_dump(mode='json')


def render_summary(insights: dict):
    satisfaction = insights.get("searchSessionSatisfaction")
    overall_rows = [
        {"Metric": "Monthly Active Users",       "Value": insights.get("monthlyActiveUsers", "—")},
        {"Metric": "Weekly Active Users",         "Value": insights.get("weeklyActiveUsers",  "—")},
        {"Metric": "Employees",                   "Value": insights.get("employeeCount",      "—")},
        {"Metric": "Total Signups",               "Value": insights.get("totalSignups",       "—")},
        {"Metric": "Search Session Satisfaction", "Value": f"{satisfaction:.1%}" if satisfaction is not None else "—"},
    ]
    st.subheader("Overall")
    st.dataframe(pd.DataFrame(overall_rows), hide_index=True, use_container_width=True)

    product_rows = []
    for label, key in [
        ("Search",    "searchActiveUsers"),
        ("Assistant", "assistantActiveUsers"),
        ("Agents",    "agentsActiveUsers"),
    ]:
        obj = insights.get(key) or {}
        product_rows.append({
            "Product":              label,
            "Monthly Active Users": obj.get("monthlyActiveUsers", "—"),
            "Weekly Active Users":  obj.get("weeklyActiveUsers",  "—"),
        })
    st.subheader("Active Users by Product")
    st.dataframe(pd.DataFrame(product_rows), hide_index=True, use_container_width=True)

    ss = insights.get("searchSummary") or {}
    cs = insights.get("chatSummary")   or {}
    usage_rows = [
        {
            "":             "Search",
            "MAU":          ss.get("monthlyActiveUsers", "—"),
            "WAU":          ss.get("weeklyActiveUsers",  "—"),
            "Total Volume": ss.get("numSearches",        "—"),
            "Unique Users": ss.get("numSearchUsers",     "—"),
        },
        {
            "":             "Chat",
            "MAU":          cs.get("monthlyActiveUsers", "—"),
            "WAU":          cs.get("weeklyActiveUsers",  "—"),
            "Total Volume": cs.get("numChats",           "—"),
            "Unique Users": cs.get("numChatUsers",       "—"),
        },
    ]
    st.subheader("Search & Chat Usage")
    st.dataframe(pd.DataFrame(usage_rows), hide_index=True, use_container_width=True)


def plot_timeseries(insights: dict, metric_key: str):
    data = insights.get(metric_key)
    if not data:
        st.warning(f"No data available for metric: {metric_key}")
        return

    title, y_label = METRIC_LABELS.get(metric_key, (metric_key, "Count"))

    rows = []
    for item in data.get("countInfo", []):
        epoch = ((item.get("period") or {}).get("start") or {}).get("epochSeconds")
        rows.append({
            "Date": datetime.fromtimestamp(epoch).strftime("%Y-%m-%d") if epoch else None,
            y_label: item["count"],
        })

    df = pd.DataFrame(rows)
    fig = px.line(df, x="Date", y=y_label, title=title,
                  labels={"Date": "Date", y_label: y_label})
    fig.update_yaxes(rangemode="tozero")
    st.plotly_chart(fig)


# Sidebar controls
with st.sidebar:
    st.header("Settings")
    default_end = datetime.now().date() - timedelta(days=1)
    default_start = default_end - timedelta(days=30)

    start_date = st.date_input("Start date", value=default_start, max_value=default_end)
    end_date = st.date_input("End date", value=default_end, min_value=start_date)

    selected_metrics = st.multiselect(
        "Charts to display",
        options=list(METRIC_LABELS.keys()),
        default=list(METRIC_LABELS.keys())[:3],
        format_func=lambda k: METRIC_LABELS[k][0],
    )

    fetch = st.button("Update Report")

if fetch:
    with st.spinner("Fetching insights..."):
        st.session_state["insights_data"] = get_insights(start_date, end_date)

insights = st.session_state.get("insights_data")
if insights:
    tab_summary, tab_charts = st.tabs(["Summary", "Charts"])

    with tab_summary:
        render_summary(insights)

    with tab_charts:
        for metric_key in selected_metrics:
            plot_timeseries(insights, metric_key)
else:
    st.info("Select a date range and click Update Report to load charts.")
