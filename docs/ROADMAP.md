# Roadmap

## Completed in the current research prototype

- [x] Reusable CSV validation and synthetic development-data generator
- [x] Calendar, lag, and rolling-window feature engineering
- [x] Chronological holdout evaluation and persistence-baseline comparison in the generic pipeline
- [x] LightGBM model with scikit-learn fallback
- [x] CLI, FastAPI endpoints, Streamlit dashboard, and core tests
- [x] Historical RTM dataset cleaning and hourly preparation for the current experiment
- [x] Retrospective weather enrichment for four Indian cities
- [x] Random Forest next-hour RTM trader-agent experiment and saved test signals
- [x] Training-derived relative-volatility bands with explicit non-financial-risk caveat
- [x] User-downloaded IEX DAM CSV import adapter

## Next priorities

1. **Data provenance and quality**
   - Record source file names, download timestamps, market product, units, timezone, interval convention, and transformation history.
   - Add validation tests for session identifiers, repeated timestamps across sessions, missing intervals, and DAM-versus-RTM separation.
   - Preserve raw source files separately from cleaned and derived data.

2. **Stronger time-series evaluation**
   - Extend the historical window and use multiple rolling-origin / walk-forward folds.
   - Compare the trader agent with persistence and simple seasonal baselines on identical forecast origins.
   - Report performance by hour, price regime, and volatility regime.
   - Add prediction intervals and evaluate their coverage before presenting uncertainty estimates.

3. **Point-in-time exogenous features**
   - Integrate verified demand/load data with clear geographic and market definitions.
   - Use weather forecasts available at each forecast origin; do not substitute retrospective observations for future forecasts.
   - Add news/event features only with source timestamps, publication-time controls, and leakage checks.

4. **Model benchmarking**
   - Add a reproducible Chronos / TimesFM benchmark harness with pinned versions, hardware notes, forecast-origin definitions, and identical evaluation windows.
   - Store predictions and metrics as versioned artifacts; do not compare numbers from different test periods as if they were directly comparable.

5. **Operational safeguards**
   - Add automated data-quality and model-regression tests.
   - Add model/version metadata, drift monitoring, logging, and reproducible environment setup.
   - Keep live trading disabled; require human review and independent risk controls for any future operational use.

## Scope note

The current RTM experiment is a portfolio research prototype on a limited historical period. The DAM import adapter is separate from the RTM dataset. The weather file contains retrospective observations, not future forecasts. No verified national/state demand feed or production news feed is currently integrated.
