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
        raise ValueError('Stop attenuation must be at most 74 dB.')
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

# low-pass impulse response: h[n] = 2f if n=0, else sin(2πfn)/(πn), f->normalized cutoff 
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
    #normalize frequencies (nyquist ->0.5)
    df = transition / fs
    f1 /= fs

    band = filter_type in ('Band Pass', 'Band Stop')
    if band:
        f2 /= fs
    if band and f1 >= f2:
     raise ValueError('f1 must be less than f2.')
    
    #shift cutoff frequencies by half the transition band 3alshan net2kd en eltransition beyhsal within the specified range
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

    edges = (f1, f2) if band else (f1,)
    # shiffted cutoff frequencies must be within (0, 0.5) and f1 < f2 for band filters
    if not all(0 < f < 0.5 for f in edges) or (band and f1 >= f2):
        raise ValueError('Invalid cutoff frequencies for this fs and transition band.')
    
    window, N = choose_window(stop_attenuation, df)
    M = (N - 1) // 2
    positive = [ideal_response(filter_type, n, f1, f2) * window_value(window, n, N) for n in range(M + 1)]
    coefficients = Signal(range(-M, M + 1), positive[:0:-1] + positive, name='FIR Coefficients', alias='H')
    coefficients.window = window
    coefficients.adjusted_cutoffs = (f1, f2) if band else (f1,)
    return coefficients

# fills ay missing indeces b zeroes 3lshan n3ml correct convolution 
def dense_signal(signal):
    indices = range(signal.min_index, signal.max_index + 1)
    samples = signal.to_dict()
    return Signal(indices, [samples.get(n, 0.0) for n in indices], fs=signal.fs)


def direct_filtering(signal, coefficients):
    result = convolve_signals(dense_signal(signal), coefficients)
    result.fs = signal.fs
    return result



def fast_filtering(signal, coefficients, fs):
    #fill gaps 
    signal = dense_signal(signal)
    #find length eloutput signal and its starting indx
    length = signal.n_samples + coefficients.n_samples - 1
    start = signal.min_index + coefficients.min_index
    #zero pad signals to length eloutput signal
    x = Signal(range(length), np.pad(signal.samples, (0, length - signal.n_samples)))
    h = Signal(range(length), np.pad(coefficients.samples, (0, length - coefficients.n_samples)))
    #x(n) -> X(k), h(n) -> H(k), Y(k) = X(k)*H(k), y(n) = IDFT(Y(k)) (actual filtering)
    X = compute_dft(x, fs)
    H = compute_dft(h, fs)
    Y = FourierSpectrum(X.coefficients * H.coefficients, fs, indices=range(start, start + length))
    return compute_idft(Y, name='FIR Filtered (Frequency Domain)', alias='F')


def filter_signal(signal, filter_type='Low Pass', fs=8000, f1=1500, stop_attenuation=50, transition=500, f2=2500, method='Direct'):

    coefficients = design_fir(filter_type, fs, f1, stop_attenuation, transition, f2)
    if method == 'Direct':
        result = direct_filtering(signal, coefficients)
    else:
        result = fast_filtering(signal, coefficients, fs)
        
    result.name = f'{filter_type} Filtered ({method})'
    result.alias = 'F'
    result.fs = signal.fs
    result.filter_coefficients = coefficients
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
        AlgorithmParam('method', 'Method', 'choice', 'Direct', options=['Direct', 'Frequency Domain']),
    ]
)
