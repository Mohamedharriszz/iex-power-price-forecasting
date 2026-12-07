import streamlit as st
import pandas as pd
from pathlib import Path
from src.data import generate_demo_data
from src.pipeline import train_evaluate, forecast_next
from src.signals import add_market_signals
st.set_page_config(page_title="IEX Market Intelligence",layout="wide")
st.title("India Electricity Market | Price Forecasting")
st.caption("Research prototype • demo data is synthetic, not official IEX data")
upload=st.file_uploader("Upload hourly market CSV",type=["csv"])
if upload:
    Path("data").mkdir(exist_ok=True); Path("data/upload.csv").write_bytes(upload.getvalue()); data_path="data/upload.csv"
else:
    data_path="data/demo_hourly.csv"
    if st.button("Generate synthetic demo dataset"):
        Path("data").mkdir(exist_ok=True); generate_demo_data().to_csv(data_path,index=False); st.success("Synthetic demo data generated")
if Path(data_path).exists():
    df=pd.read_csv(data_path); st.subheader("Market data preview"); st.dataframe(df.tail(20),use_container_width=True)
    if st.button("Train and evaluate"):
        with st.spinner("Training model..."): metrics=train_evaluate(data_path)
        st.session_state["metrics"]=metrics; st.success("Training completed")
    if "metrics" in st.session_state:
        m=st.session_state["metrics"]; a,b,c=st.columns(3); a.metric("MAE",f"{m['model']['mae']:.3f}"); b.metric("RMSE",f"{m['model']['rmse']:.3f}"); c.metric("Directional accuracy",f"{m['model']['directional_accuracy_pct']:.1f}%")
        st.write("Holdout comparison",pd.DataFrame([m["model"],m["baseline_lag_24"]],index=["ML model","24-hour naive baseline"]))
    horizon=st.slider("Forecast horizon (hours)",1,72,24)
    if st.button("Generate forecast"):
        try:
            fc=add_market_signals(forecast_next(data_path,horizon)); st.line_chart(fc.set_index("timestamp")["forecast_price"]); st.dataframe(fc,use_container_width=True)
        except FileNotFoundError: st.warning("Train the model first")
else: st.info("Generate demo data or upload a CSV to begin.")
