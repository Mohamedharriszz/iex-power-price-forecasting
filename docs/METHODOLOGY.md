# Methodology

1. Parse timestamps as UTC, coerce numeric price, remove invalid records, sort and deduplicate timestamps.
2. Build calendar features plus price lags (1, 2, 24, 48, 168 hours) and shifted rolling statistics (24 and 168 hours). Shifted windows prevent direct use of the current target in its own features.
3. Split chronologically; do not randomly shuffle time-series observations.
4. Train a gradient-boosted tree model and compare with a 24-hour lag baseline on the identical holdout.
5. Report MAE, RMSE, sMAPE, and directional accuracy. Metrics are meaningful only relative to the dataset, time period, target definition, and evaluation protocol.
6. Generate recursive forecasts. Exogenous features are held at their last observed values in this prototype; this is a simplifying assumption and should be replaced by weather/load forecasts in a serious deployment.

Chronos and TimesFM are planned as optional benchmark candidates. No results for those models are implied by this repository.
