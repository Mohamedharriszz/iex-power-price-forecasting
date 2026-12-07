# Architecture

```text
CSV / approved market feeds
        |
        v
Ingestion + validation (src/data.py)
        |
        v
Time/calendar + lag/rolling features (src/features.py)
        |
        v
Chronological train / holdout split
        |
        +--> Naive 24-hour baseline
        +--> LightGBM / sklearn fallback
        |
        v
Metrics + saved artifact + holdout predictions
        |
        +--> FastAPI (/health, /train, /forecast)
        +--> Streamlit dashboard
        +--> UP / DOWN / FLAT / WATCH monitoring labels
```

The first version uses file-based CSV input and local artifacts. Production extensions should add a durable time-series store, scheduled ingestion, feature store, model registry, observability, authentication, and approval gates.
