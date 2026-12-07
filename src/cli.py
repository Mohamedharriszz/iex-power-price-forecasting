import argparse
from src.data import generate_demo_data
from src.pipeline import train_evaluate, forecast_next
from src.signals import add_market_signals

def main():
    p=argparse.ArgumentParser(description="IEX market price forecasting prototype"); sub=p.add_subparsers(dest="command",required=True)
    d=sub.add_parser("demo"); d.add_argument("--rows",type=int,default=2400); d.add_argument("--output",default="data/demo_hourly.csv")
    t=sub.add_parser("train"); t.add_argument("--input",required=True); t.add_argument("--model",default="lightgbm",choices=["lightgbm","random_forest"])
    f=sub.add_parser("forecast"); f.add_argument("--input",required=True); f.add_argument("--horizon",type=int,default=24)
    a=p.parse_args()
    if a.command=="demo":
        from pathlib import Path
        Path(a.output).parent.mkdir(parents=True,exist_ok=True); generate_demo_data(a.rows).to_csv(a.output,index=False); print(f"Synthetic demo data written to {a.output}")
    elif a.command=="train": print(train_evaluate(a.input,a.model))
    else: print(add_market_signals(forecast_next(a.input,a.horizon)).to_string(index=False))
if __name__=="__main__": main()
