"""End-to-end run on SYNTHETIC data, so it works without a download."""
import numpy as np
import pandas as pd
from climate.model import evaluate
from climate.risk import risk_index

rng = np.random.default_rng(42)
dates = pd.date_range("2000-01-01", "2023-12-31")
places, scores = [], []
for _ in range(40):
    lat, lon = rng.uniform(33, 42), rng.uniform(-124, -115)
    season = np.sin(2 * np.pi * (dates.dayofyear - 100) / 365)
    warming = np.linspace(0, (42 - lat) / 3, len(dates))
    frame = pd.DataFrame({"tmax": 20 + 9 * season + warming + rng.normal(0, 3, len(dates)),
                          "prcp": rng.gamma(0.3, 8, len(dates)),
                          "wind": rng.gamma(4, 1, len(dates))}, index=dates)
    places.append([lat, lon])
    scores.append(risk_index(frame.loc["2014":], frame.loc[:"2013"]))
print("Synthetic demo:", evaluate(places, scores))
