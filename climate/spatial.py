"""Distance metrics and k-nearest-neighbor interpolation."""
import numpy as np

EARTH_KM = 6371.0088


def haversine(lat1, lon1, lat2, lon2):
    """Great-circle distance in kilometers."""
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    return 2 * EARTH_KM * np.arcsin(np.sqrt(a))


def euclidean(lat1, lon1, lat2, lon2):
    """Flat-plane distance in degrees; only reasonable over small areas."""
    return np.hypot(np.subtract(lat2, lat1), np.subtract(lon2, lon1))


def knn_interpolate(lat, lon, lats, lons, values, k=5, metric=haversine):
    """Inverse-distance weighted estimate from the k closest stations with data."""
    lats, lons, values = (np.asarray(a, dtype=float) for a in (lats, lons, values))
    ok = ~np.isnan(values)
    if not ok.any():
        return np.nan
    dist = metric(lat, lon, lats[ok], lons[ok])
    near = np.argsort(dist)[:k]
    if dist[near[0]] == 0:
        return float(values[ok][near[0]])
    return float(np.average(values[ok][near], weights=1 / dist[near]))
