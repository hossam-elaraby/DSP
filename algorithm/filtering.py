import math

import numpy as np

from algorithm.base import AlgorithmParam, DSPAlgorithm
from algorithm.convolution import convolve_signals
from algorithm.fourier import compute_dft, compute_idft, FourierSpectrum
from signal_model import Signal


def choose_window(stop_attenuation, transition_band):
    if stop_attenuation <= 21:
        window, factor = 'rectangular', 0.9
    elif stop_attenuation <= 44:
        window, factor = 'hann', 3.1
    elif stop_attenuation <= 53:
        window, factor = 'hamming', 3.3
    elif stop_attenuation <= 74:
        window, factor = 'blackman', 5.5
    else:
        raise ValueError('Stopband attenuation must not exceed 74 dB.')
    N = math.ceil(factor / transition_band)
    if N % 2 == 0:
        N += 1
    return window, N


def window_value(window, n, N):
    if window == 'rectangular' or N == 1:
        return 1.0
    if window == 'hann':
        return 0.5 + 0.5 * math.cos(2 * math.pi * n / N)
    if window == 'hamming':
        return 0.54 + 0.46 * math.cos(2 * math.pi * n / N)
    return 0.42 + 0.5 * math.cos(2 * math.pi * n / (N - 1)) + 0.08 * math.cos(4 * math.pi * n / (N - 1))


def ideal_lowpass(n, f):
    return 2 * f if n == 0 else math.sin(2 * math.pi * f * n) / (math.pi * n)


def ideal_response(filter_type, n, f1, f2=None):
    delta = float(n == 0)
    low = ideal_lowpass(n, f1)
    if filter_type == 'Low Pass':
        return low
    if filter_type == 'High Pass':
        return delta - low
    band = ideal_lowpass(n, f2) - low
    return band if filter_type == 'Band Pass' else delta - band


def design_fir(filter_type, fs, f1, stop_attenuation, transition, f2=None):
    if filter_type not in ('Low Pass', 'High Pass', 'Band Pass', 'Band Stop'):
        raise ValueError('Unknown filter type.')
    if fs <= 0 or not 0 < transition < fs / 2 or not 0 < stop_attenuation <= 74:
        raise ValueError('Enter positive Fs, attenuation (up to 74 dB), and transition bandwidth below Nyquist.')
    if not 0 < f1 < fs / 2:
        raise ValueError('First cutoff must be between zero and Nyquist.')
    band = filter_type in ('Band Pass', 'Band Stop')
    if band and (f2 is None or not f1 < f2 < fs / 2):
        raise ValueError('Band filters require 0 < f1 < f2 < Fs/2.')
    df = transition / fs
    f1 /= fs
    if band:
        f2 /= fs
    half = df / 2
    if filter_type == 'Low Pass':
        f1 += half
    elif filter_type == 'High Pass':
        f1 -= half
    elif filter_type == 'Band Pass':
        f1 -= half
        f2 += half
    else:
        f1 += half
        f2 -= half
    if not 0 < f1 < 0.5 or (band and not f1 < f2 < 0.5):
        raise ValueError('Adjusted cutoffs must be ordered and between zero and Nyquist.')
    window, N = choose_window(stop_attenuation, df)
    M = (N - 1) // 2
    positive = [ideal_response(filter_type, n, f1, f2) * window_value(window, n, N) for n in range(M + 1)]
    coefficients = Signal(range(-M, M + 1), positive[:0:-1] + positive, name='FIR Coefficients', alias='H')
    coefficients.window = window
    coefficients.adjusted_cutoffs = (f1, f2) if band else (f1,)
    return coefficients


def dense_signal(signal):
    indices = range(signal.min_index, signal.max_index + 1)
    samples = signal.to_dict()
    return Signal(indices, [samples.get(n, 0.0) for n in indices], fs=signal.fs)


def direct_filtering(signal, coefficients):
    result = convolve_signals(dense_signal(signal), coefficients)
    result.fs = signal.fs
    return result



def fast_filtering(signal, coefficients, fs):
    signal = dense_signal(signal)
    length = signal.n_samples + coefficients.n_samples - 1
    start = signal.min_index + coefficients.min_index
    x = Signal(range(length), np.pad(signal.samples, (0, length - signal.n_samples)))
    h = Signal(range(length), np.pad(coefficients.samples, (0, length - coefficients.n_samples)))
    X = compute_dft(x, fs)
    H = compute_dft(h, fs)
    Y = FourierSpectrum(X.coefficients * H.coefficients, fs, indices=range(start, start + length))
    return compute_idft(Y, name='FIR Filtered (Frequency Domain)', alias='F')


def filter_signal(signal, filter_type='Low Pass', fs=8000, f1=1500, stop_attenuation=50, transition=500, f2=2500, method='Both'):
    if signal.n_samples == 0:
        raise ValueError('Input signal is empty.')
    coefficients = design_fir(filter_type, fs, f1, stop_attenuation, transition, f2)
    direct = direct_filtering(signal, coefficients) if method in ('Direct', 'Both') else None
    fast = fast_filtering(signal, coefficients, fs) if method in ('Frequency Domain', 'Both') else None
    result = direct if direct is not None else fast
    result.name = f'{filter_type} Filtered ({method})'
    result.alias = 'F'
    result.fs = fs
    result.filter_coefficients = coefficients
    result.direct_result = direct.copy() if direct is not None else None
    result.fast_result = fast.copy() if fast is not None else None
    result.filter_difference = float(np.max(np.abs(direct.samples - fast.samples))) if method == 'Both' else None
    return result


ALGORITHM = DSPAlgorithm(
    name='FIR Filtering', category='single_signal', run_func=filter_signal,
    params=[
        AlgorithmParam('filter_type', 'Filter type', 'choice', 'Low Pass', options=['Low Pass', 'High Pass', 'Band Pass', 'Band Stop']),
        AlgorithmParam('fs', 'Sampling frequency (Hz)', 'float', 8000, min_value=0.000001, max_value=1000000000),
        AlgorithmParam('f1', 'Cutoff / f1 (Hz)', 'float', 1500, min_value=0, max_value=1000000000),
        AlgorithmParam('f2', 'f2 (Hz, band only)', 'float', 2500, min_value=0, max_value=1000000000),
        AlgorithmParam('stop_attenuation', 'Stop attenuation (dB)', 'float', 50, min_value=0.000001, max_value=74),
        AlgorithmParam('transition', 'Transition band (Hz)', 'float', 500, min_value=0.000001, max_value=1000000000),
        AlgorithmParam('method', 'Method', 'choice', 'Both', options=['Direct', 'Frequency Domain', 'Both']),
    ]
)
