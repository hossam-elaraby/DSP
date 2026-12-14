import numpy as np
import math
class FourierSpectrum:
    def __init__(self, coefficients, sampling_frequency):
        self.coefficients = np.asarray(coefficients, dtype=complex).copy()
        self.sampling_frequency = float(sampling_frequency)

    @property
    def frequencies(self):
        size = self.coefficients.size
        bin_width = self.sampling_frequency / size

        return np.asarray([
            index * bin_width
            for index in range(size)
        ])

    @property
    def amplitudes(self):
        return np.asarray([
            math.hypot(coefficient.real, coefficient.imag)
            for coefficient in self.coefficients
        ])

    @property
    def phases(self):
        phases = np.asarray([
            math.atan2(coefficient.imag, coefficient.real)
            for coefficient in self.coefficients
        ])
        phases[np.isclose(phases, math.pi, atol=1e-12, rtol=0)] = -math.pi
        return phases