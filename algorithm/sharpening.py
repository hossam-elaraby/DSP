import numpy as np

from algorithm.base import DSPAlgorithm
from signal_model import Signal


def first_derivative(sig):
    """y(n) = x(n) - x(n-1).  Output has N-1 samples."""
    x = np.asarray(sig.samples, dtype=float)
    if len(x) < 2:
        raise ValueError("Signal needs at least 2 samples.")
    y = x[1:] - x[:-1]
    start = sig.min_index
    return Signal(list(range(start, start + len(y))), y.tolist(),
                  name="FirstDerivative", alias="D1")


def second_derivative(sig):
    """y(n) = x(n+1) - 2x(n) + x(n-1).  Output has N-2 samples."""
    x = np.asarray(sig.samples, dtype=float)
    if len(x) < 3:
        raise ValueError("Signal needs at least 3 samples.")
    y = x[2:] - 2 * x[1:-1] + x[:-2]
    start = sig.min_index
    return Signal(list(range(start, start + len(y))), y.tolist(),
                  name="SecondDerivative", alias="D2")


FIRST_DERIVATIVE_ALGO = DSPAlgorithm(
    name="First Derivative",
    category="single_signal",
    run_func=first_derivative,
    description="y(n) = x(n) - x(n-1)",
)

SECOND_DERIVATIVE_ALGO = DSPAlgorithm(
    name="Second Derivative",
    category="single_signal",
    run_func=second_derivative,
    description="y(n) = x(n+1) - 2x(n) + x(n-1)",
)