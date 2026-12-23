import numpy as np
from data.generate_data import generate
from src.preprocessing import prepare
from src.model import analyze


def test_calibration_holdout_and_fixed_predictions():
    raw = generate()
    test = prepare(raw)
    assert len(test) == 1000 and test.record.is_unique
    assert test.probability.between(0, 1).all()
    assert test.baseline.nunique() == 1
    a = analyze(test, "5% assumed", 40)
    b = analyze(test, "20% assumed", 40)
    assert a["detail"].equals(b["detail"])
    np.testing.assert_allclose(a["comparison"].iloc[0, :2], b["comparison"].iloc[0, :2])
    assert b["comparison"].iloc[0, 2] > a["comparison"].iloc[0, 2]
