"""Regression of a risk score on location features."""
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler


def make_model():
    return make_pipeline(PolynomialFeatures(2, include_bias=False), StandardScaler(), Ridge(alpha=1.0))


def evaluate(features, target):
    """Leave-one-station-out error, next to a predict-the-mean baseline."""
    X, y = np.asarray(features, float), np.asarray(target, float)
    pred = cross_val_predict(make_model(), X, y, cv=LeaveOneOut())
    base = np.array([np.delete(y, i).mean() for i in range(len(y))])
    return {"mae": float(np.abs(pred - y).mean()), "baseline_mae": float(np.abs(base - y).mean())}
