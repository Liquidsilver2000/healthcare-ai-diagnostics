import pandas as pd
from sklearn.model_selection import train_test_split
from data.generate_data import FEATURES
from src.model import fit_probabilities


def prepare(raw: pd.DataFrame) -> pd.DataFrame:
    if raw[FEATURES].isna().any().any() or not raw.record.is_unique:
        raise ValueError("Complete measurements and unique records are required.")
    train, rest = train_test_split(raw, test_size=0.4, random_state=17, stratify=raw.condition)
    calibration, test = train_test_split(
        rest, test_size=0.5, random_state=17, stratify=rest.condition
    )
    p = fit_probabilities(train, calibration, test)
    return test.assign(
        probability=p,
        baseline=train.condition.mean(),
        cohort=test.A.ge(0).map({True: "A ≥ 0", False: "A < 0"}),
    ).sort_values("record")
