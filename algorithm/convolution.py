from algorithm.base import DSPAlgorithm
from signal_model import Signal


def convolve_signals(a, b):
    """Linear convolution. Output starts at a.min_index + b.min_index."""
    if a.n_samples == 0 or b.n_samples == 0:
        raise ValueError("Both signals must contain samples.")

    x = [float(value) for value in a.samples]
    h = [float(value) for value in b.samples]

    # The result starts at (first index of x) + (first index of h)
    start = a.min_index + b.min_index
    length = len(x) + len(h) - 1

    new_indices = []
    new_samples = []

    # y(n) = sum of x(k) * h(n-k)
    for n in range(length):
        total = 0.0
        for k in range(len(x)):
            if 0 <= n - k < len(h):
                total += x[k] * h[n - k]
        new_indices.append(start + n)
        new_samples.append(total)

    return Signal(new_indices, new_samples, name="Convolution", alias="CV")


ALGORITHM = DSPAlgorithm(
    name="Convolution",
    category="two_signals",
    run_func=convolve_signals,
    description="Linear convolution of two signals.",
)