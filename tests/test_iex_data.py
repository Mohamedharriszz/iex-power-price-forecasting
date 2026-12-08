import pandas as pd
import pytest
from src.iex_data import load_iex_dam_csv


def test_iex_hourly_export_converts_hour_to_utc(tmp_path):
    source = tmp_path / "iex.csv"
    rows = []
    for day in range(1, 6):
        for hour in range(1, 25):
            rows.append({"Date": f"{day:02d}-09-2025", "Hour": hour, "MCP (Rs/MWh)": 3000})
    pd.DataFrame(rows).to_csv(source, index=False)
    result = load_iex_dam_csv(source)
    assert list(result.columns) == ["timestamp", "price"]
    assert result["timestamp"].dt.tz is not None
    assert result.iloc[0]["price"] == 3000
    assert len(result) == 120


def test_iex_time_block_rows_aggregate_to_hour(tmp_path):
    source = tmp_path / "iex_blocks.csv"
    rows = []
    for day in range(1, 6):
        for hour in range(24):
            for quarter in range(4):
                start = hour * 60 + quarter * 15
                end = start + 15
                block = f"{start // 60:02d}:{start % 60:02d} - {end // 60:02d}:{end % 60:02d}"
                rows.append({"Date": f"{day:02d}-09-2025", "Time Block": block, "MCP (Rs/MWh)": 2500})
    pd.DataFrame(rows).to_csv(source, index=False)
    result = load_iex_dam_csv(source)
    assert len(result) == 120
    assert result.iloc[0]["price"] == 2500


def test_iex_missing_price_column_fails(tmp_path):
    source = tmp_path / "bad.csv"
    pd.DataFrame({"Date": ["01-09-2025"], "Hour": [1], "Other": [3]}).to_csv(source, index=False)
    with pytest.raises(ValueError, match="MCP price column"):
        load_iex_dam_csv(source)
