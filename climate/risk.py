"""Extreme-weather risk indices: share of observed days above a local threshold."""


def exceedance(series, baseline, quantile=0.95):
    """Share of days in `series` above the baseline period's quantile."""
    observed = series.dropna()
    if observed.empty or baseline.dropna().empty:
        return float("nan")
    return float((observed > baseline.quantile(quantile)).mean())


def risk_index(current, baseline, weights=(("tmax", 0.4), ("prcp", 0.4), ("wind", 0.2))):
    """Weighted mean of exceedance rates, renormalized over available variables."""
    scores = {}
    for name, weight in weights:
        # Rain thresholds use wet days only, so dry days do not set the bar at zero.
        base = baseline[name][baseline[name] > 0] if name == "prcp" else baseline[name]
        value = exceedance(current[name], base)
        if value == value:
            scores[name] = (value, weight)
    total = sum(w for _, w in scores.values())
    return sum(v * w for v, w in scores.values()) / total if total else float("nan")
