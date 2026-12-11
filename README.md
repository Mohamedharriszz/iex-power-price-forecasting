# IEX AI Electricity Price Forecasting & RTM Trader Decision-Support System

An end-to-end, research-oriented AI/ML portfolio project that analyzes historical Indian Energy Exchange (IEX) Real-Time Market (RTM) data and evaluates next-hour electricity price forecasts and market-direction signals. It combines data cleaning and hourly aggregation, retrospective weather-feature enrichment, time-series and machine-learning experiments, a Random Forest decision-support agent, and a Streamlit dashboard with a FastAPI prototype.

**Core technologies:** Python, Pandas, NumPy, scikit-learn, LightGBM, Chronos-T5, TimesFM, FastAPI, Streamlit, Git, and GitHub.

**Project focus:** electricity price forecasting, time-series analysis, feature engineering, model benchmarking, data pipelines, API development, and AI-assisted decision support.

> **Important:** This is an experimental decision-support prototype, not a live trading system or financial advice. It does not place trades. Historical test metrics do not guarantee future performance.

## Current RTM experiment

The committed RTM experiment covers **8 November–8 December 2026**.

| Dataset / artifact | Contents |
|---|---|
| `data/processed/rtm_clean_15min.csv` | 2,968 cleaned 15-minute RTM records; session identifiers are retained |
| `data/processed/rtm_hourly.csv` | 744 hourly slots, including two hours with missing RTM prices |
| `data/processed/rtm_weather_enriched.csv` | 744 hourly rows with retrospective weather observations for Delhi, Mumbai, Chennai, and Kolkata |
| `artifacts/rtm_ai_trader_signals.csv` | Historical one-hour-ahead test predictions and decision-support signals |
| `artifacts/rtm_trader_agent_report.json` | Model, evaluation, signal-count, and risk-band summary |
| `artifacts/rtm_trader_feature_importance.csv` | Random Forest feature-importance output |
| `artifacts/risk_thresholds.json` | Training-derived relative-volatility thresholds |

The two missing hourly prices are retained as missing observations; they are not represented as real market prices. Weather columns are retrospective observations, not future weather forecasts. The current dataset does **not** contain a verified national/state electricity-demand feed or a production news-event feed.

## RTM trader-agent evaluation

The committed report records a Random Forest next-hour experiment with a chronological split:

| Metric | Recorded result |
|---|---:|
| Training observations | 401 |
| Test observations | 172 |
| MAE | ₹808.65/MWh |
| RMSE | ₹1,129.86/MWh |
| Persistence-baseline MAE | ₹1,267.32/MWh |
| Directional accuracy | 75.58% |
| Active-signal accuracy | 76.07% |

These are results for this specific historical test window and target definition. The test period is limited, so the figures should be treated as preliminary rather than proof of generalization. The confidence field is a heuristic, **not** a calibrated probability.

### Risk labels

The dashboard shows LOW / MEDIUM / HIGH relative-volatility categories using thresholds derived from the training data. These are descriptive research bands, **not calibrated financial risk limits**.

## View the RTM dashboard

The dashboard reads the committed files in `artifacts/`. From the repository root, install the dependencies and launch:

```bash
pip install -r requirements.txt
streamlit run dashboard/app.py
```

The dashboard includes historical test metrics, actual-versus-predicted prices, signal and risk distributions, filters, downloadable signal rows, and feature importance.

## Run the reusable forecasting prototype

The CLI can generate synthetic data for a software smoke test. Synthetic data is only for development and must never be presented as observed IEX market data.

```bash
pip install -r requirements.txt
python -m src.cli demo --rows 2400 --output data/demo_hourly.csv
python -m src.cli train --input data/demo_hourly.csv
```

The generic FastAPI service exposes:

- `GET /health`
- `POST /train`
- `POST /forecast`

Start it with:

```bash
uvicorn src.api:app --reload
```

The API/CLI pipeline is a separate reusable baseline workflow; it is not the same artifact as the RTM Random Forest dashboard. The API's default input is the synthetic demo CSV unless a different data path is supplied. Train the generic pipeline before using its forecast endpoint so that its model artifact exists.

## Data handling and methodology notes

- Preserve the market product, session, timestamp, and source-unit definitions.
- The RTM raw observations are 15-minute records with multiple session identifiers; do not deduplicate solely on timestamp.
- The hourly RTM file contains two missing price slots. Do not silently fill them with fabricated prices.
- The weather enrichment uses retrospective observations and must not be treated as a point-in-time future forecast.
- Use chronological splits for time-series evaluation and guard against target leakage.
- Compare against a persistence baseline on the same test window.
- See `docs/METHODOLOGY.md`, `docs/ARCHITECTURE.md`, and `docs/DATA_DICTIONARY.md` for the reusable pipeline documentation.

## Optional IEX DAM CSV adapter

`src/iex_data.py` provides an adapter for user-downloaded IEX **Day-Ahead Market (DAM)** CSV exports. DAM and RTM are different market products; do not mix them in one training series. See `docs/IEX_DATA_IMPORT.md` and verify the original export's headers, interval convention, time zone, and price units before using it.

## Tests

Run the repository test suite from the project root:

```bash
pytest -q
```

## Current limitations and next research steps

- The committed trader-agent evaluation covers a short historical window.
- No verified live market feed or live trading integration is included.
- Retrospective weather observations are not future weather forecasts.
- A reliable demand/load dataset and timestamp-aligned news/event data are not yet integrated into the RTM agent.
- Risk bands are relative-volatility categories, not calibrated financial risk controls.
- Chronos and TimesFM were explored separately; this repository does not claim their benchmark results as part of the committed RTM dashboard.
- Further work should include longer out-of-time evaluation, walk-forward validation, uncertainty calibration, data provenance, drift monitoring, and human review.

See [the roadmap](docs/ROADMAP.md) for planned extensions.
