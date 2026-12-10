
import streamlit as st
import pandas as pd
import json
from pathlib import Path

st.set_page_config(
    page_title="IEX AI Power Market Intelligence",
    page_icon="⚡",
    layout="wide"
)

BASE = Path(__file__).resolve().parents[1]
ART = BASE / "artifacts"

@st.cache_data
def load_data():
    signals = pd.read_csv(ART / "rtm_ai_trader_signals.csv")
    signals["timestamp"] = pd.to_datetime(signals["timestamp"])
    with open(ART / "rtm_trader_agent_report.json") as f:
        report = json.load(f)
    importance = pd.read_csv(ART / "rtm_trader_feature_importance.csv")
    return signals, report, importance

try:
    signals, report, importance = load_data()
except Exception as e:
    st.error(f"Could not load trader results: {e}")
    st.stop()

st.title("⚡ IEX AI Power Market Intelligence")
st.caption("Real historical RTM dataset | Random Forest trader decision-support prototype")

st.warning(
    "Research prototype only. These are historical test results, not live "
    "market recommendations. Confidence is a heuristic, not a calibrated probability. "
    "Live trading is disabled."
)

st.subheader("Model performance")
a, b, c, d = st.columns(4)
a.metric("Directional accuracy", f"{report['directional_accuracy_pct']:.2f}%")
b.metric("MAE", f"₹{report['MAE_INR_MWh']:,.2f}/MWh")
c.metric("RMSE", f"₹{report['RMSE_INR_MWh']:,.2f}/MWh")
d.metric("Test observations", f"{report['testing_samples']}")

st.caption(
    f"Model: {report['model']} | Market: {report['market']} | "
    f"Training samples: {report['training_samples']} | "
    f"Forecast horizon: {report['forecast_horizon']}"
)

st.divider()
st.subheader("Historical trader signals")

x, y, z = st.columns(3)
x.metric("UP signals", report["UP_signals"])
y.metric("DOWN signals", report["DOWN_signals"])
z.metric("FLAT signals", report["FLAT_signals"])

left, right = st.columns(2)
with left:
    st.markdown("**Actual vs predicted price (₹/MWh)**")
    chart = signals.set_index("timestamp")[["actual_price", "predicted_price"]]
    st.line_chart(chart)
with right:
    st.markdown("**Signal distribution**")
    st.bar_chart(signals["signal"].value_counts())

st.divider()
st.subheader("Risk distribution")
st.bar_chart(signals["risk"].value_counts())

st.subheader("Explore historical signals")
signals_filter = st.multiselect(
    "Signal type",
    options=["UP", "DOWN", "FLAT"],
    default=["UP", "DOWN", "FLAT"]
)
risk_filter = st.multiselect(
    "Risk level",
    options=sorted(signals["risk"].dropna().unique().tolist()),
    default=sorted(signals["risk"].dropna().unique().tolist())
)

filtered = signals[
    signals["signal"].isin(signals_filter) &
    signals["risk"].isin(risk_filter)
].sort_values("timestamp", ascending=False)

st.write(f"Showing {len(filtered)} of {len(signals)} historical test observations")
st.dataframe(filtered, use_container_width=True, hide_index=True)

st.download_button(
    "Download historical trader signals CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="iex_rtm_trader_signals.csv",
    mime="text/csv"
)

st.divider()
st.subheader("Model feature importance")
st.bar_chart(
    importance.sort_values("importance", ascending=False)
             .head(10)
             .set_index("feature")["importance"]
)

st.caption(
    "Feature importance indicates model usage, not causal influence. "
    "Evaluation is based on the available historical RTM test period."
)
