# Climate Analytics Engine

A Python backend for daily NOAA station data: cleaning, spatial gap filling, anomalies and extreme-weather risk.

| Module | What it does |
|---|---|
| `climate/data.py` | Reads GHCN-Daily by-year CSVs, drops quality-flagged rows, converts units |
| `climate/spatial.py` | Haversine and Euclidean distance, inverse-distance KNN interpolation |
| `climate/series.py` | Monthly climatology, anomalies, rolling anomalies, seasonal variance |
| `climate/risk.py` | Weighted share of days above baseline 95th percentiles |
| `climate/model.py` | Ridge regression with polynomial features, leave-one-station-out scoring |

## Run

    pip install -r requirements.txt
    python -m pytest
    python demo.py

## Status and limits

Tests and the demo use synthetic data. The pipeline has not yet been validated on real NOAA records, so no accuracy figures are claimed. The regression describes risk across stations; it does not forecast.
