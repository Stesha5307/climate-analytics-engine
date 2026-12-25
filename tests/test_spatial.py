import numpy as np
from climate.spatial import haversine, knn_interpolate


def test_one_degree_of_latitude():
    assert abs(haversine(0, 0, 1, 0) - 111.2) < 0.1


def test_interpolation_skips_missing_and_weights_by_distance():
    got = knn_interpolate(0, 0, [1, -1, 0.1], [0, 0, 0], [10, 20, np.nan], k=2)
    assert abs(got - 15) < 1e-6
