import numpy as np
import pandas as pd

def add_market_signals(forecast: pd.DataFrame, threshold_pct: float = 3.0) -> pd.DataFrame:
    out=forecast.copy()
    vals=out["forecast_price"].astype(float)
    change=vals.pct_change().fillna(0)*100
    out["change_pct"]=change
    out["signal"]=["UP" if x>=threshold_pct else "DOWN" if x<=-threshold_pct else "FLAT" for x in change]
    if len(out): out.loc[out.index[0],"signal"]="WATCH"
    out["signal_note"]="Model-derived monitoring indicator; not a trading instruction."
    return out
