import pandas as pd
TARGET = "price"
EXCLUDE = {"timestamp", TARGET}

def make_features(df: pd.DataFrame) -> pd.DataFrame:
    x = df.copy().sort_values("timestamp").reset_index(drop=True)
    ts = pd.to_datetime(x["timestamp"], utc=True)
    x["hour"] = ts.dt.hour; x["dayofweek"] = ts.dt.dayofweek; x["month"] = ts.dt.month
    x["dayofyear"] = ts.dt.dayofyear; x["is_weekend"] = (ts.dt.dayofweek >= 5).astype(int)
    for lag in (1, 2, 24, 48, 168):
        x[f"price_lag_{lag}"] = x[TARGET].shift(lag)
    for window in (24, 168):
        x[f"price_roll_mean_{window}"] = x[TARGET].shift(1).rolling(window).mean()
        x[f"price_roll_std_{window}"] = x[TARGET].shift(1).rolling(window).std()
    return x.dropna().reset_index(drop=True)

def feature_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if c not in EXCLUDE]
