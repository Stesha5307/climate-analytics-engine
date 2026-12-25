"""A daily time series for one station and variable."""
import pandas as pd


class StationSeries:
    def __init__(self, station, values):
        self.station = station
        self.values = values.sort_index().asfreq("D")

    def climatology(self):
        """Mean for each calendar month."""
        return self.values.groupby(self.values.index.month).mean()

    def anomalies(self):
        """Departure from that month's long-run mean."""
        return self.values - self.values.groupby(self.values.index.month).transform("mean")

    def rolling_anomaly(self, days=30):
        return self.anomalies().rolling(days, min_periods=days // 2).mean()

    def seasonal_variance(self):
        return self.values.groupby(self.values.index.month).var()
