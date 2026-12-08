# Importing official IEX Day-Ahead Market data

## Source and scope
Use the official IEX Day-Ahead Market (DAM) Market Snapshot page:
https://www.iexindia.com/market-data/day-ahead-market/market-snapshot

IEX states that 15-minute time-block data is available from 1 April 2022 onwards. The page offers interval and delivery-period selectors and an Export action. Download the data through the site's own export control; this project does not scrape the page or bypass access restrictions.

## First import: hourly DAM
1. Open the official IEX DAM Market Snapshot page.
2. Select **Hourly** as the interval.
3. Select a historical delivery date/range available to you.
4. Use the page's **Export** control and save the CSV.
5. Upload the CSV into this repository's `data/raw/` folder (or upload it directly into the Colab session).
6. Inspect the CSV headers before importing. The adapter supports a timestamp + MCP layout, date + hour + MCP, or date + time block + MCP.
7. Run the adapter command shown in the README / notebook instructions.

## Important data rules
- Use DAM consistently. Do not mix DAM, RTM, HP-DAM, or other market products in one target series.
- Prefer MCP (Market Clearing Price). Weighted MCP is used only when no MCP column exists.
- The source reports MCP in Rs/MWh. Do not mix it with homepage trend values shown in Rs/kWh. If converting, divide Rs/MWh by 1,000 and record the conversion.
- Timestamps are interpreted in Asia/Kolkata and converted to UTC for the model.
- 15-minute records are averaged within each clock hour to match the current hourly model. This is an arithmetic average, not volume-weighted.
- Missing intervals are not filled with fabricated values. Review gaps before training.
- Keep the original downloaded CSV unchanged and record its download date, selected market product, interval, delivery dates, and source URL.
- Follow IEX terms and any applicable data-use/licensing conditions.

## Validation
After import, check row count, date range, duplicates, nulls, and missing hourly intervals. Do not train on a file until its product, units, timezone, and interval are confirmed.
