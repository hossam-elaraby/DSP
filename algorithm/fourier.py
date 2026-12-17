import math

import numpy as np

from signal_model import Signal
from fourier_spectrum_model import FourierSpectrum

def fourier_transform(values, inverse=False):
    data = np.asarray(values, dtype=complex)
    size = data.size
    direction = 1.0 if inverse else -1.0
    scale = 1.0 / size if inverse else 1.0
    transformed = np.empty(size, dtype=complex)

    for frequency_index in range(size):
        total = 0j
        for sample_index, sample in enumerate(data):
            angle = direction * 2.0 * math.pi * frequency_index * sample_index / size
            total += sample * np.exp(1j * angle)
        transformed[frequency_index] = total * scale
    return transformed

def compute_dft(signal, sampling_frequency):
    coefficients = fourier_transform(signal.samples)
    return FourierSpectrum(
        coefficients,
        sampling_frequency,
        indices=signal.indices
    )


def compute_idft(spectrum, name="IDFT Reconstructed", alias="R"):
    values = fourier_transform(spectrum.coefficients, inverse=True)

    return Signal(
        indices=spectrum.indices.tolist(),
        samples=values.real.tolist(),
        name=name,
        alias=alias,
        fs=spectrum.sampling_frequency
    )
    
def read_amplitude_phase_file(file_path, sampling_frequency):
    coefficients = []

    with open(file_path, "r", encoding="utf-8-sig") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            amplitude, phase = map(
                lambda x: float(x.rstrip("fF")),
                line.replace(",", " ").split()
            )

            coefficients.append(amplitude * np.exp(1j * phase))

    return FourierSpectrum(np.asarray(coefficients), sampling_frequency)

__all__ = [
    "FourierSpectrum",
    "compute_dft",
    "compute_idft",
    "fourier_transform",
    "read_amplitude_phase_file",
]
