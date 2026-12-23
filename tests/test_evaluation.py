import numpy as np
from src.evaluation import rates, counts, expected


def test_manual_confusion():
    cm = counts([0, 0, 0, 1, 1, 1], [0, 0, 1, 1, 0, 1])
    np.testing.assert_array_equal(cm, [[2, 1], [1, 2]])
    assert np.isclose(rates(cm)["PPV (%)"], 200 / 3)
    np.testing.assert_allclose(
        expected(np.array([[90, 10], [20, 80]]), 0.05), [[855, 95], [10, 40]]
    )
    assert np.isnan(rates(np.array([[9, 0], [1, 0]]))["PPV (%)"])
