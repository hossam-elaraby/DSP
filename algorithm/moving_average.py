import numpy as np

from algorithm.base import DSPAlgorithm, AlgorithmParam
from signal_model import Signal


def moving_average(sig, window_size=3):
    """y(n) = (1/W) * sum_{k=0}^{W-1} x(n+k).  Output has N-W+1 samples."""
    w = int(window_size)
    x = np.asarray(sig.samples, dtype=float)
    if w < 1:
        raise ValueError("Window size must be at least 1.")
    if w > len(x):
        raise ValueError(f"Window size ({w}) is larger than the signal length ({len(x)}).")
    y = np.convolve(x, np.ones(w) / w, mode="valid")
    start = sig.min_index
    return Signal(list(range(start, start + len(y))), y.tolist(),
                  name=f"MovingAvg(W={w})", alias="MA")


ALGORITHM = DSPAlgorithm(
    name="Moving Average",
    category="single_signal",
    run_func=moving_average,
    params=[
        AlgorithmParam(
            name="window_size",
            label="Window size (points)",
            param_type="int",
            default_value=3,
            min_value=1,
            max_value=100000,
            step=1,
        )
    ],
    description="Smooths the signal by averaging a user-defined number of points.",
)