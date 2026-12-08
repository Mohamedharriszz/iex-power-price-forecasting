import argparse
from pathlib import Path

from src.data import generate_demo_data
from src.iex_data import load_iex_dam_csv
from src.pipeline import train_evaluate, forecast_next
from src.signals import add_market_signals


def main():
    parser = argparse.ArgumentParser(description="IEX market price forecasting prototype")
    sub = parser.add_subparsers(dest="command", required=True)

    demo = sub.add_parser("demo")
    demo.add_argument("--rows", type=int, default=2400)
    demo.add_argument("--output", default="data/demo_hourly.csv")

    train = sub.add_parser("train")
    train.add_argument("--input", required=True)
    train.add_argument("--model", default="lightgbm", choices=["lightgbm", "random_forest"])

    forecast = sub.add_parser("forecast")
    forecast.add_argument("--input", required=True)
    forecast.add_argument("--horizon", type=int, default=24)

    import_iex = sub.add_parser("import-iex", help="Normalize a downloaded official IEX DAM CSV export")
    import_iex.add_argument("--input", required=True, help="Path to original IEX CSV export")
    import_iex.add_argument("--output", default="data/iex_dam_hourly.csv")

    args = parser.parse_args()
    if args.command == "demo":
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        generate_demo_data(args.rows).to_csv(args.output, index=False)
        print(f"Synthetic demo data written to {args.output}")
    elif args.command == "train":
        print(train_evaluate(args.input, args.model))
    elif args.command == "forecast":
        print(add_market_signals(forecast_next(args.input, args.horizon)).to_string(index=False))
    elif args.command == "import-iex":
        result = load_iex_dam_csv(args.input, args.output)
        print(f"Imported {len(result)} hourly DAM rows to {args.output}")
        print(f"UTC range: {result['timestamp'].min()} -> {result['timestamp'].max()}")
        print("Price column: MCP (source unit retained; expected INR/MWh). Verify the original export.")


if __name__ == "__main__":
    main()
