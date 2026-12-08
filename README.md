# IEX Power Price Forecasting & Market Intelligence

An end-to-end, research-oriented forecasting platform for India's electricity market. The initial release provides a reproducible LightGBM baseline, chronological evaluation, forecast decision-support signals, a FastAPI service, and a Streamlit dashboard.

> **Data integrity:** The bundled demo generator creates synthetic hourly data for development only. It is not official IEX data. No model accuracy is claimed until the pipeline is evaluated on a verified, held-out real dataset.

## Capabilities
- CSV ingestion and schema validation for hourly market prices and exogenous features.
- Calendar, lag, and rolling-window feature engineering.
- LightGBM model with a scikit-learn fallback.
- Naive baseline comparison using the same chronological holdout.
- MAE, RMSE, sMAPE, and directional accuracy.
- Recursive multi-step forecasting and UP / DOWN / FLAT / WATCH decision-support labels.
- FastAPI forecast endpoints and a Streamlit dashboard.
- Optional Chronos and TimesFM benchmark plan (not enabled by default).

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.cli demo --rows 2400 --output data/demo_hourly.csv
python -m src.cli train --input data/demo_hourly.csv
```

Launch the dashboard:
```bash
streamlit run dashboard/app.py
```

Launch the API:
```bash
uvicorn src.api:app --reload
```

## Input data
The CSV expects a timestamp and target price column. Optional exogenous columns can include demand, temperature, humidity, wind generation, solar generation, and renewable share. See [data dictionary](docs/DATA_DICTIONARY.md).

Only use data you are licensed and authorized to access. Verify market definitions, time zones, units, missing intervals, and any market-rule changes before training.

## Project structure
- `src/`: ingestion, features, modeling, evaluation, pipeline, signals, CLI, API
- `dashboard/`: Streamlit dashboard
- `docs/`: architecture, methodology, data dictionary, roadmap
- `experiments/`: Chronos / TimesFM benchmark plan
- `tests/`: core tests

## Important limitations
This is a portfolio/research decision-support prototype, not a trading system or financial advice. Signals are model-derived indicators, not guaranteed price movements. Add operational monitoring, data-quality checks, backtesting, risk controls, and human review before any real-world use.

## Roadmap
See [ROADMAP.md](docs/ROADMAP.md) for planned extensions including official data adapters, probabilistic forecasts, event/news features, model registry, and drift monitoring.


## Official IEX DAM data import
A CSV adapter for user-downloaded official IEX Day-Ahead Market exports is available in `src/iex_data.py`. See [the import guide](docs/IEX_DATA_IMPORT.md). The adapter normalizes hourly or 15-minute exports to hourly UTC timestamps and a `price` target. Source MCP values are retained in Rs/MWh; do not combine market products or price units.
