import numpy as np


def counts(truth, predicted) -> np.ndarray:
    y = np.asarray(truth, dtype=bool)
    p = np.asarray(predicted, dtype=bool)
    return np.array([[sum(~y & ~p), sum(~y & p)], [sum(y & ~p), sum(y & p)]])


def ratio(numerator, denominator) -> float:
    return numerator / denominator if denominator else np.nan


def rates(cm: np.ndarray) -> dict:
    tn, fp, fn, tp = cm.ravel()
    return {
        "Sensitivity (%)": 100 * ratio(tp, tp + fn),
        "Specificity (%)": 100 * ratio(tn, tn + fp),
        "PPV (%)": 100 * ratio(tp, tp + fp),
    }


def expected(cm: np.ndarray, prevalence: float) -> np.ndarray:
    tn, fp, fn, tp = cm.ravel()
    sensitivity = ratio(tp, tp + fn)
    specificity = ratio(tn, tn + fp)
    return 1000 * np.array(
        [
            [(1 - prevalence) * specificity, (1 - prevalence) * (1 - specificity)],
            [prevalence * (1 - sensitivity), prevalence * sensitivity],
        ]
    )
