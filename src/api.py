from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.pipeline import train_evaluate, forecast_next
from src.signals import add_market_signals
app=FastAPI(title="IEX Price Forecasting API",version="0.1.0",description="Research prototype; synthetic demo data is not official IEX data.")
class ForecastRequest(BaseModel):
    data_path: str = "data/demo_hourly.csv"
    horizon: int = Field(default=24,ge=1,le=168)
@app.get("/health")
def health(): return {"status":"ok","service":"iex-price-forecasting"}
@app.post("/train")
def train(data_path: str = "data/demo_hourly.csv"):
    try: return train_evaluate(data_path)
    except Exception as e: raise HTTPException(status_code=400,detail=str(e))
@app.post("/forecast")
def forecast(req: ForecastRequest):
    try: return add_market_signals(forecast_next(req.data_path,req.horizon)).to_dict(orient="records")
    except Exception as e: raise HTTPException(status_code=400,detail=str(e))
