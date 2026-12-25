import pandas as pd
from climate.series import StationSeries


def test_anomalies_average_to_zero_within_each_month():
    idx = pd.date_range("2020-01-01", "2021-12-31")
    s = StationSeries("X", pd.Series(range(len(idx)), index=idx, dtype=float))
    a = s.anomalies()
    assert a.groupby(a.index.month).mean().abs().max() < 1e-9
