import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from sklearn.metrics import precision_score, recall_score, f1_score

st.set_page_config(
    page_title="JalRakshak AI",
    page_icon="💧",
    layout="wide"
)

st.title("💧 JalRakshak AI")
st.caption("Intelligent Campus Water Monitoring System")
st.info("Software prototype | Simulated sensor data")

# Load model results
df = pd.read_csv("detection_results_v2.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Sidebar
st.sidebar.title("Monitoring Controls")

selected_date = st.sidebar.date_input(
    "Select date",
    value=df["timestamp"].min().date(),
    min_value=df["timestamp"].min().date(),
    max_value=df["timestamp"].max().date()
)

show_all = st.sidebar.checkbox("Show all days", value=True)

if show_all:
    data = df.copy()
else:
    data = df[df["timestamp"].dt.date == selected_date].copy()

alerts = data[data["suspected_leak"] == 1]

# Key metrics
c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Water consumption",
    f"{data['flow_lpm'].sum():,.0f} L"
)

c2.metric(
    "Average flow",
    f"{data['flow_lpm'].mean():.2f} L/min"
)

c3.metric(
    "Flagged readings",
    len(alerts)
)

c4.metric(
    "System status",
    "Inspect" if len(alerts) else "Normal"
)

# Water consumption chart
st.subheader("Water Consumption Monitoring")

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=data["timestamp"],
    y=data["flow_lpm"],
    mode="lines",
    name="Water flow",
    line=dict(color="#16a085")
))

fig.add_trace(go.Scatter(
    x=alerts["timestamp"],
    y=alerts["flow_lpm"],
    mode="markers",
    name="Suspected leakage",
    marker=dict(color="red", size=6)
))

fig.update_layout(
    template="plotly_dark",
    xaxis_title="Time",
    yaxis_title="Flow (L/min)",
    height=450
)

st.plotly_chart(fig, width="stretch")

# Alert system
st.subheader("Maintenance Alerts")

if len(alerts):
    st.warning(
        f"{len(alerts)} readings require inspection."
    )

    st.dataframe(
        alerts[["timestamp", "flow_lpm"]],
     width="stretch"
    )
else:
    st.success("No suspected leakage in selected data.")

# Model comparison
st.subheader("AI Model Performance")

comparison = []

for version, filename in [
    ("Version 1", "detection_results.csv"),
    ("Version 2", "detection_results_v2.csv")
]:
    result = pd.read_csv(filename)

    actual = result["simulated_leak"]
    predicted = result["suspected_leak"]

    comparison.append({
        "Model": version,
        "Precision (%)": round(
            precision_score(actual, predicted, zero_division=0) * 100, 2
        ),
        "Recall (%)": round(
            recall_score(actual, predicted, zero_division=0) * 100, 2
        ),
        "F1 Score (%)": round(
            f1_score(actual, predicted, zero_division=0) * 100, 2
        )
    })

st.dataframe(
    pd.DataFrame(comparison),
    width="stretch"
)

# Download report
st.download_button(
    "Download Monitoring Report",
    data=data.to_csv(index=False),
    file_name="jalrakshak_report.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "Developed by Arun Bedi | JalRakshak AI"
)

st.caption(
    "Suspected leaks require human verification. "
    "Real-world sensor validation is pending."
)
