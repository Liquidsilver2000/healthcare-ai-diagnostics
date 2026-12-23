import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from data.generate_data import FEATURES
from src.evaluation import counts, rates, expected


def fit_probabilities(
    train: pd.DataFrame, calibration: pd.DataFrame, test: pd.DataFrame
) -> np.ndarray:
    classifier = make_pipeline(StandardScaler(), LogisticRegression())
    classifier.fit(train[FEATURES], train.condition)
    sigmoid = LogisticRegression(C=1000)
    sigmoid.fit(
        classifier.decision_function(calibration[FEATURES])[:, None], calibration.condition
    )
    return sigmoid.predict_proba(classifier.decision_function(test[FEATURES])[:, None])[:, 1]


def analyze(test: pd.DataFrame, decision: str, setting: int) -> dict:
    prevalence = {"5% assumed": 0.05, "20% assumed": 0.20}[decision]
    detail = test.assign(predicted=test.probability.ge(setting / 100).astype(int))
    rows = []
    matrices = []
    for col in ["probability", "baseline"]:
        cm = counts(test.condition, test[col] >= setting / 100)
        projected = expected(cm, prevalence)
        rows.append(rates(projected))
        matrices.append(projected)
    scores = pd.DataFrame(rows, index=["Calibrated logistic", "Training prevalence"])
    return dict(comparison=scores, detail=detail, expected=matrices[0], threshold=setting / 100)
