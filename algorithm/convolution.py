import numpy as np

from algorithm.base import DSPAlgorithm
from signal_model import Signal


def convolve_signals(a, b):
    """Linear convolution. Output starts at a.min_index + b.min_index."""
    if a.n_samples == 0 or b.n_samples == 0:
        raise ValueError("Both signals must contain samples.")
    y = np.convolve(np.asarray(a.samples, float), np.asarray(b.samples, float), mode="full")
    start = a.min_index + b.min_index
    return Signal(list(range(start, start + len(y))), y.tolist(),
                  name="Convolution", alias="CV")


ALGORITHM = DSPAlgorithm(
    name="Convolution",
    category="two_signals",
    run_func=convolve_signals,
    description="Linear convolution of two signals.",
)