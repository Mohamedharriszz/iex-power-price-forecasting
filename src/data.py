from pathlib import Path
import numpy as np
import pandas as pd

REQUIRED = {"timestamp", "price"}

def load_market_data(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True)
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["timestamp", "price"]).sort_values("timestamp")
    df = df.drop_duplicates("timestamp", keep="last").reset_index(drop=True)
    if len(df) < 100:
        raise ValueError("At least 100 valid hourly observations are required.")
    return df

def generate_demo_data(rows: int = 2400, seed: int = 7) -> pd.DataFrame:
    """Generate synthetic development data; never represents actual IEX observations."""
    if rows < 100:
        raise ValueError("rows must be >= 100")
    rng = np.random.default_rng(seed)
    ts = pd.date_range("2024-01-01", periods=rows, freq="h", tz="UTC")
    hour = ts.hour.to_numpy(); dow = ts.dayofweek.to_numpy(); doy = ts.dayofyear.to_numpy()
    demand = 150_000 + 18_000*np.sin(2*np.pi*(hour-8)/24) + 8_000*np.cos(2*np.pi*doy/365) + rng.normal(0, 3500, rows)
    temperature = 27 + 7*np.sin(2*np.pi*(doy-100)/365) + 3*np.sin(2*np.pi*(hour-8)/24) + rng.normal(0, 1.2, rows)
    renewable = np.clip(25 + 12*np.sin(2*np.pi*(hour-6)/24) + rng.normal(0, 4, rows), 0, 60)
    price = 3.2 + 0.000018*(demand-150000) + 0.018*(temperature-27) - 0.012*renewable + 0.45*np.sin(2*np.pi*hour/24) + 0.2*(dow>=5) + rng.normal(0, .22, rows)
    return pd.DataFrame({"timestamp":ts, "price":np.maximum(price, .1), "demand_mw":demand, "temperature_c":temperature, "renewable_share_pct":renewable})
