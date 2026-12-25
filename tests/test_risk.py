import pandas as pd
from climate.risk import risk_index


def test_hotter_period_scores_higher():
    base = pd.DataFrame({"tmax": range(100), "prcp": range(100), "wind": range(100)})
    assert risk_index(base + 20, base) > risk_index(base, base)
