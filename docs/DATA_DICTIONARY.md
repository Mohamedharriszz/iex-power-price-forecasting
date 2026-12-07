# Data dictionary

Required columns:
- `timestamp`: hourly observation timestamp; parsed as UTC.
- `price`: numeric target price in a consistent unit/currency (document the source unit).

Optional numeric exogenous columns (examples):
- `demand_mw`: demand in MW.
- `temperature_c`: temperature in Celsius.
- `humidity_pct`: relative humidity percentage.
- `wind_generation_mw`: wind generation in MW.
- `solar_generation_mw`: solar generation in MW.
- `renewable_share_pct`: renewable share percentage.

All rows must refer to the same market product and interval convention. Document daylight-saving handling, missing hours, revisions, and source provenance before combining feeds.
