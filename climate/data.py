"""Load and clean NOAA GHCN-Daily data in its long "by year" CSV format."""
import pandas as pd

ELEMENTS = {"TMAX": "tmax", "PRCP": "prcp", "AWND": "wind"}
COLUMNS = ["station", "date", "element", "value", "mflag", "qflag", "sflag", "time"]


def load_ghcn(path):
    raw = pd.read_csv(path, header=None, names=COLUMNS, dtype={"date": str, "qflag": str})
    return clean(raw)


def clean(raw):
    """Drop quality-flagged rows and convert tenths to C, mm and m/s."""
    keep = raw[raw.element.isin(ELEMENTS) & raw.qflag.isna()].copy()
    keep["value"] = keep.value / 10
    keep["date"] = pd.to_datetime(keep.date, format="%Y%m%d")
    wide = keep.pivot_table(index=["station", "date"], columns="element", values="value")
    return wide.rename(columns=ELEMENTS).reindex(columns=list(ELEMENTS.values())).reset_index()
