import pandas as pd
from src.data import generate_demo_data
from src.features import make_features
from src.evaluation import regression_metrics
from src.signals import add_market_signals

def test_demo_data_schema():
    df=generate_demo_data(400); assert {"timestamp","price"}.issubset(df.columns); assert len(df)==400

def test_features_are_lagged():
    feat=make_features(generate_demo_data(500)); assert "price_lag_24" in feat; assert feat.iloc[0]["price_lag_24"] < 100

def test_metrics_are_finite():
    m=regression_metrics([1,2,3],[1,2,4]); assert m["mae"]>=0 and m["rmse"]>=0

def test_signal_labels():
    f=pd.DataFrame({"forecast_price":[3.0,3.3,3.1]}); out=add_market_signals(f); assert out.iloc[0]["signal"]=="WATCH"; assert set(out.signal).issubset({"WATCH","UP","DOWN","FLAT"})
