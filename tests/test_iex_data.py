import pandas as pd
import pytest
from src.iex_data import load_iex_dam_csv


def test_iex_hourly_export_converts_hour_to_utc(tmp_path):
    source = tmp_path / "iex.csv"
    pd.DataFrame({
        "Date": ["01-09-2025"] * 100,
        "Hour": list(range(1, 25)) * 4 + [1, 2, 3, 4],
        "MCP (Rs/MWh)": [3000] * 100,
    }).to_csv(source, index=False)
    result = load_iex_dam_csv(source)
    assert list(result.columns) == ["timestamp", "price"]
    assert result["timestamp"].dt.tz is not None
    assert result.iloc[0]["price"] == 3000


def test_iex_time_block_rows_aggregate_to_hour(tmp_path):
    source = tmp_path / "iex_blocks.csv"
    rows = []
    for day in range(1, 5):
        for block, price in [("00:00 - 00:15", 1000), ("00:15 - 00:30", 2000),
                             ("00:30 - 00:45", 3000), ("00:45 - 01:00", 4000)]:
            rows.append({"Date": f"{day:02d}-09-2025", "Time Block": block, "MCP (Rs/MWh)": price})
    # Duplicate the four days to meet the adapter's minimum hourly sample size.
    rows = rows * 25
    pd.DataFrame(rows).to_csv(source, index=False)
    result = load_iex_dam_csv(source)
    assert result.iloc[0]["price"] == 2500


def test_iex_missing_price_column_fails(tmp_path):
    source = tmp_path / "bad.csv"
    pd.DataFrame({"Date": ["01-09-2025"], "Hour": [1], "Other": [3]}).to_csv(source, index=False)
    with pytest.raises(ValueError, match="MCP price column"):
        load_iex_dam_csv(source)
