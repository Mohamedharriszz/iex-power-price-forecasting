from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from src.data import load_market_data
from src.features import make_features, feature_columns
from src.models import build_model
from src.evaluation import regression_metrics

def train_evaluate(data_path: str, model_name: str = "lightgbm", test_fraction: float = .2, artifact_dir: str = "artifacts"):
    raw=load_market_data(data_path)
    featured=make_features(raw)
    if len(featured)<50: raise ValueError("Not enough rows after feature engineering")
    split=int(len(featured)*(1-test_fraction))
    train,test=featured.iloc[:split],featured.iloc[split:]
    cols=feature_columns(featured)
    model=build_model(model_name); model.fit(train[cols],train["price"])
    pred=model.predict(test[cols])
    baseline=test["price_lag_24"].to_numpy()
    metrics={"model":regression_metrics(test["price"],pred),"baseline_lag_24":regression_metrics(test["price"],baseline),"train_rows":len(train),"test_rows":len(test),"features":cols}
    Path(artifact_dir).mkdir(parents=True,exist_ok=True)
    joblib.dump({"model":model,"features":cols,"model_name":model_name},Path(artifact_dir)/"model.joblib")
    pd.DataFrame({"timestamp":test["timestamp"],"actual":test["price"],"prediction":pred,"baseline":baseline}).to_csv(Path(artifact_dir)/"holdout_predictions.csv",index=False)
    return metrics

def forecast_next(data_path: str, horizon: int = 24, artifact_path: str = "artifacts/model.joblib") -> pd.DataFrame:
    if not 1<=horizon<=168: raise ValueError("horizon must be between 1 and 168 hours")
    raw=load_market_data(data_path)
    bundle=joblib.load(artifact_path); model=bundle["model"]; cols=bundle["features"]
    history=raw.copy(); rows=[]
    for _ in range(horizon):
        next_ts=pd.to_datetime(history["timestamp"].iloc[-1],utc=True)+pd.Timedelta(hours=1)
        new={c:history[c].iloc[-1] for c in history.columns if c not in ("timestamp","price")}
        new.update(timestamp=next_ts,price=float(history["price"].iloc[-1]))
        candidate=pd.concat([history,pd.DataFrame([new])],ignore_index=True)
        feat=make_features(candidate).iloc[[-1]]
        value=float(model.predict(feat[cols])[0])
        new["price"]=value; history=pd.concat([history,pd.DataFrame([new])],ignore_index=True)
        rows.append({"timestamp":next_ts,"forecast_price":value})
    return pd.DataFrame(rows)
