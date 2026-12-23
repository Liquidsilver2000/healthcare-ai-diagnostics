import pandas as pd
import numpy as np

FEATURES = list("ABCDEF")


def generate(seed: int = 42, scale: float = 1.0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(round(5000 * scale), 6))
    x[:, 3] = 0.45 * x[:, 0] + 0.9 * x[:, 3]
    logit = -1.4 + x @ np.array([1.1, -0.7, 0.4, 0.65, 0.25, -0.3])
    d = pd.DataFrame(x, columns=FEATURES)
    d["condition"] = rng.binomial(1, 1 / (1 + np.exp(-logit)))
    d["record"] = np.arange(len(d))
    return d
