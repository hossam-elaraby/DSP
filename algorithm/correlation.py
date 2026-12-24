# import math
# from pathlib import Path

# import numpy as np

# from algorithm.base import AlgorithmParam, DSPAlgorithm
# from signal_model import Signal

# # Computes the periodic correlation of two signals
# #3nd koll shift mulitply elsignals and sum them up then divide by N (length of elsignal)
# def _periodic_correlation(x, y, normalized):
#     N = len(x)
#     values = [sum(x[n] * y[(n + lag) % N] for n in range(N)) / N for lag in range(N)]
#     if normalized:
#         scale = math.sqrt(sum(x * x) * sum(y * y)) / N
#         values = [value / scale if scale else 0.0 for value in values]
#     return values


 

# def cross_correlation(a, b, normalized=True, periodic=True):
#      #validates elsignals
#     if not a.n_samples or not b.n_samples:
#         raise ValueError('Both signals must contain samples.')
#     #pads them with zeros 3lshan yeb2a 3ndhom same length
#     if periodic:
#         N = max(a.n_samples, b.n_samples)
#     else:
#         N = a.n_samples + b.n_samples - 1
#     x = np.pad(a.samples, (0, N - a.n_samples))
#     y = np.pad(b.samples, (0, N - b.n_samples))
#      #computes corr and returns a signal with the correlation values and the indices
#     values = _periodic_correlation(x, y, normalized)
#     return Signal(range(N), values, name='Correlation', alias='CR')


# def auto_correlation(a, normalized=True, periodic=True):
#     result = cross_correlation(a, a, normalized, periodic)
#     result.name = 'Auto Correlation'
#     result.alias = 'AC'
#     return result

# direct_correlation = cross_correlation

# #beygeeb elshift where signals are most similar
# def time_delay(a, b, fs=100, periodic=True):
#     # computes correlation and finds the peak index
#     result = cross_correlation(a, b, periodic=periodic)
#     peak = int(np.argmax(result.samples))
#     if periodic:
#         delay = peak
#         lag = peak if peak <= result.n_samples // 2 else peak - result.n_samples
#     else:
#         lag = peak if peak < b.n_samples else peak - result.n_samples
#         delay = lag
#     signed_lag = lag + b.min_index - a.min_index
#     result.name = 'Time Delay Correlation'
#     result.delay_samples = delay
#     result.delay_seconds = delay / fs
#     result.signed_delay_samples = signed_lag
#     result.signed_delay_seconds = signed_lag / fs
#     result.peak_index = peak
#     return result


# def read_template(path):
#     rows = [line.replace(',', ' ').split() for line in Path(path).read_text(encoding='utf-8-sig').splitlines() if line.strip()]
#     if len(rows) >= 4 and all(len(row) == 1 for row in rows[:3]) and all(len(row) == 2 for row in rows[3:]):
#         rows = rows[3:]
#     if all(len(row) == 1 for row in rows):
#         return Signal(range(len(rows)), [float(row[0]) for row in rows], name=Path(path).stem)
#     return Signal([int(float(row[0])) for row in rows], [float(row[1]) for row in rows], name=Path(path).stem)


# def class_score(signal, templates):
#     return sum(float(np.max(direct_correlation(signal, template).samples)) for template in templates) / len(templates)


# def classify_signal(signal, class_a, class_b):
#     a = class_score(signal, class_a)
#     b = class_score(signal, class_b)
#     return ('Class A' if a > b else 'Class B' if b > a else 'Tie'), a, b


# def load_class(folder):
#     files = sorted(path for path in Path(folder).iterdir() if path.is_file() and path.suffix.lower() == '.txt')
#     if not files:
#         raise ValueError('The class folder must contain .txt signals.')
#     return [read_template(path) for path in files]


# def classify_from_folders(signal, class_a_folder, class_b_folder):
#     return classify_signal(signal, load_class(class_a_folder), load_class(class_b_folder))


# CORRELATION_ALGO = DSPAlgorithm(
#     name='Direct Correlation',
#     category='two_signals',
#     run_func=direct_correlation,
#     params=[AlgorithmParam('normalized', 'Normalized', 'bool', True)]
# )

# AUTO_CORRELATION_ALGO = DSPAlgorithm(
#     name='Auto Correlation',
#     category='single_signal',
#     run_func=auto_correlation,
#     params=[AlgorithmParam('normalized', 'Normalized', 'bool', True),AlgorithmParam('periodic', 'Periodic signal', 'bool', True)]
# )

# TIME_DELAY_ALGO = DSPAlgorithm(
#     name='Time Delay',
#     category='two_signals',
#     run_func=time_delay,
#     params=[
#         AlgorithmParam(
#             'fs', 'Sampling frequency (Hz)', 'float', 100,
#             min_value=0.000001, max_value=1000000000
#         )
#     ]
# )

# CLASSIFICATION_ALGO = DSPAlgorithm(
#     name='Signal Classification',
#     category='classification',
#     run_func=classify_from_folders
# )
import math
from pathlib import Path

import numpy as np

from algorithm.base import AlgorithmParam, DSPAlgorithm
from signal_model import Signal


# Computes the periodic (circular) correlation of two signals
#3nd koll shift mulitply elsignals and sum them up then divide by N (length of elsignal)
def _periodic_correlation(x, y, normalized):
    N = len(x)
    values = [sum(x[n] * y[(n + lag) % N] for n in range(N)) / N for lag in range(N)]
    if normalized:
        scale = math.sqrt(sum(x * x) * sum(y * y)) / N
        values = [value / scale if scale else 0.0 for value in values]
    return values


# Computes the non-periodic (linear) correlation of two signals
# no wrap around, lags go from -(len(x)-1) to len(y)-1
def _linear_correlation(x, y, normalized):
    N1, N2 = len(x), len(y)
    values = []
    for lag in range(-(N1 - 1), N2):
        total = 0.0
        for n in range(N1):
            # only overlapping samples, no wrap around
            if 0 <= n + lag < N2:
                total += x[n] * y[n + lag]
        values.append(total)
    if normalized:
        scale = math.sqrt(sum(x * x) * sum(y * y))
        values = [value / scale if scale else 0.0 for value in values]
    return values


def cross_correlation(a, b, normalized=True, periodic=True):
    #validates elsignals
    if not a.n_samples or not b.n_samples:
        raise ValueError('Both signals must contain samples.')

    if periodic:
        #pads them with zeros 3lshan yeb2a 3ndhom same length
        N = max(a.n_samples, b.n_samples)
        x = np.pad(a.samples, (0, N - a.n_samples))
        y = np.pad(b.samples, (0, N - b.n_samples))
        values = _periodic_correlation(x, y, normalized)
        indices = range(N)
    else:
        # mesh m7tagin padding hena
        x = np.asarray(a.samples)
        y = np.asarray(b.samples)
        values = _linear_correlation(x, y, normalized)
        indices = range(-(a.n_samples - 1), b.n_samples)

    #returns a signal with the correlation values and the lags
    return Signal(indices, values, name='Correlation', alias='CR')


def auto_correlation(a, normalized=True, periodic=True):
    result = cross_correlation(a, a, normalized, periodic)
    result.name = 'Auto Correlation'
    result.alias = 'AC'
    return result


direct_correlation = cross_correlation


#beygeeb elshift where signals are most similar
def time_delay(a, b, fs=100, periodic=True):
    if fs <= 0:
        raise ValueError('Sampling frequency must be positive.')

    # computes correlation and finds the peak index
    result = cross_correlation(a, b, periodic=periodic)
    peak = int(np.argmax(result.samples))

    if periodic:
        # el shifts el akbar men N/2 ma3naha negative lag
        delay = peak
        lag = peak if peak <= result.n_samples // 2 else peak - result.n_samples
    else:
        # awel lag fel linear correlation howa -(len(a)-1)
        lag = peak - (a.n_samples - 1)
        delay = lag

    signed_lag = lag + b.min_index - a.min_index
    result.name = 'Time Delay Correlation'
    result.delay_samples = delay
    result.delay_seconds = delay / fs
    result.signed_delay_samples = signed_lag
    result.signed_delay_seconds = signed_lag / fs
    result.peak_index = peak
    return result


def read_template(path):
    rows = [line.replace(',', ' ').split() for line in Path(path).read_text(encoding='utf-8-sig').splitlines() if line.strip()]
    if len(rows) >= 4 and all(len(row) == 1 for row in rows[:3]) and all(len(row) == 2 for row in rows[3:]):
        rows = rows[3:]
    if all(len(row) == 1 for row in rows):
        return Signal(range(len(rows)), [float(row[0]) for row in rows], name=Path(path).stem)
    return Signal([int(float(row[0])) for row in rows], [float(row[1]) for row in rows], name=Path(path).stem)


def class_score(signal, templates):
    return sum(float(np.max(direct_correlation(signal, template).samples)) for template in templates) / len(templates)


def classify_signal(signal, class_a, class_b):
    a = class_score(signal, class_a)
    b = class_score(signal, class_b)
    return ('Class A' if a > b else 'Class B' if b > a else 'Tie'), a, b


def load_class(folder):
    files = sorted(path for path in Path(folder).iterdir() if path.is_file() and path.suffix.lower() == '.txt')
    if not files:
        raise ValueError('The class folder must contain .txt signals.')
    return [read_template(path) for path in files]


def classify_from_folders(signal, class_a_folder, class_b_folder):
    return classify_signal(signal, load_class(class_a_folder), load_class(class_b_folder))


CORRELATION_ALGO = DSPAlgorithm(
    name='Direct Correlation',
    category='two_signals',
    run_func=direct_correlation,
    params=[
        AlgorithmParam('normalized', 'Normalized', 'bool', True),
        AlgorithmParam('periodic', 'Periodic signal', 'bool', True)
    ]
)

AUTO_CORRELATION_ALGO = DSPAlgorithm(
    name='Auto Correlation',
    category='single_signal',
    run_func=auto_correlation,
    params=[
        AlgorithmParam('normalized', 'Normalized', 'bool', True),
        AlgorithmParam('periodic', 'Periodic signal', 'bool', True)
    ]
)

TIME_DELAY_ALGO = DSPAlgorithm(
    name='Time Delay',
    category='two_signals',
    run_func=time_delay,
    params=[
        AlgorithmParam(
            'fs', 'Sampling frequency (Hz)', 'float', 100,
            min_value=0.000001, max_value=1000000000
        ),
        AlgorithmParam('periodic', 'Periodic signal', 'bool', True)
    ]
)

CLASSIFICATION_ALGO = DSPAlgorithm(
    name='Signal Classification',
    category='classification',
    run_func=classify_from_folders
)