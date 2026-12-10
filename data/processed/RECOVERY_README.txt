IEX RTM recovery dataset
Source: RTM_Market Snapshot (2).xlsx (monthly export).
The two single-day exports were inspected and overlap the monthly export; monthly export used as the master source.
Header row: Excel row 5 (1-indexed). Summary rows excluded.
Timestamps use Date + start time from Time Block; timezone is India local time (Asia/Kolkata), stored as naive local timestamps.
15-minute rows: 2968. Hourly rows in complete hourly index: 744.
Available hourly prices: 742; missing hours retained as NaN.
Hourly price and bid/volume fields are arithmetic means of available 15-minute records.
No missing 15-minute prices; no duplicate 15-minute timestamps.
