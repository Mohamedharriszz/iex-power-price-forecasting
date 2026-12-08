"""Normalize an official IEX DAM CSV export into the project's hourly schema.

The adapter intentionally reads a user-downloaded IEX export. It does not scrape
IEX pages or bypass access controls. Prices remain in the source unit (normally
INR/MWh for the MCP column); record the exact export interval and source.
"""
from pathlib import Path
import re
import pandas as pd

IST = "Asia/Kolkata"


def _key(value: object) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value).strip().lower())


def _find(columns, candidates):
    by_key = {_key(c): c for c in columns}
    for candidate in candidates:
        if _key(candidate) in by_key:
            return by_key[_key(candidate)]
    return None


def load_iex_dam_csv(path: str | Path, output_path: str | Path | None = None) -> pd.DataFrame:
    """Read an IEX DAM CSV export and return hourly UTC rows with price in INR/MWh.

    Accepted layouts:
    - timestamp + MCP (or weighted MCP)
    - date + hour + MCP
    - date + time block + MCP (15-minute rows are averaged to the hour)

    MCP is preferred over weighted MCP. The function never silently substitutes
    weighted MCP when MCP exists but is blank on a particular row.
    """
    raw = pd.read_csv(path)
    if raw.empty:
        raise ValueError("The IEX CSV is empty.")

    timestamp_col = _find(raw.columns, ["timestamp", "delivery timestamp", "datetime"])
    date_col = _find(raw.columns, ["date", "delivery date", "deliveryday"])
    hour_col = _find(raw.columns, ["hour", "hour ending"])
    block_col = _find(raw.columns, ["time block", "timeblock", "block"])
    price_col = _find(raw.columns, ["mcp (rs/mwh)", "mcp rs/mwh", "mcp", "market clearing price"])
    if price_col is None:
        price_col = _find(raw.columns, ["weighted mcp (rs/mwh)", "weighted mcp rs/mwh", "weighted mcp"])
    if price_col is None:
        raise ValueError(f"Could not find an MCP price column. CSV columns: {list(raw.columns)}")

    price = pd.to_numeric(raw[price_col].astype(str).str.replace(",", "", regex=False).str.replace("-", "", regex=False), errors="coerce")

    if timestamp_col is not None:
        ts = pd.to_datetime(raw[timestamp_col], errors="coerce", dayfirst=True)
        if ts.dt.tz is None:
            ts = ts.dt.tz_localize(IST, ambiguous="NaT", nonexistent="NaT")
        else:
            ts = ts.dt.tz_convert(IST)
    elif date_col is not None and hour_col is not None:
        date = pd.to_datetime(raw[date_col], errors="coerce", dayfirst=True).dt.normalize()
        hour = pd.to_numeric(raw[hour_col], errors="coerce")
        # IEX hour 1 is 00:00-01:00; hour 24 is 23:00-00:00.
        ts = date + pd.to_timedelta(hour - 1, unit="h")
        ts = ts.dt.tz_localize(IST, ambiguous="NaT", nonexistent="NaT")
    elif date_col is not None and block_col is not None:
        date = pd.to_datetime(raw[date_col], errors="coerce", dayfirst=True).dt.normalize()
        starts = raw[block_col].astype(str).str.extract(r"(\d{1,2}:\d{2})")[0]
        clock = pd.to_timedelta(starts + ":00", errors="coerce")
        ts = (date + clock).dt.tz_localize(IST, ambiguous="NaT", nonexistent="NaT")
    else:
        raise ValueError("Expected timestamp, or date plus hour, or date plus time block columns.")

    out = pd.DataFrame({"timestamp": ts, "price": price})
    out = out.dropna(subset=["timestamp", "price"]).sort_values("timestamp")
    if out.empty:
        raise ValueError("No valid timestamp/price rows found. Check the IEX export headers and values.")

    # The model's current feature pipeline is hourly. Aggregate 15-minute blocks
    # by arithmetic mean and retain only observed hours (no invented values).
    out["timestamp"] = out["timestamp"].dt.floor("h")
    out = out.groupby("timestamp", as_index=False)["price"].mean()
    out["timestamp"] = out["timestamp"].dt.tz_convert("UTC")
    out = out.sort_values("timestamp").reset_index(drop=True)

    if len(out) < 100:
        raise ValueError(f"Only {len(out)} valid hourly observations found; at least 100 are required.")

    if output_path is not None:
        destination = Path(output_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        out.to_csv(destination, index=False)
    return out
