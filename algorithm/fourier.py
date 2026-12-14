from dataclasses import dataclass
import math

import numpy as np

from signal_model import Signal


def fourier_transform(values, inverse=False):
    """Apply the forward or inverse discrete Fourier transform to 1-D values."""
    data = np.asarray(values, dtype=complex)
    if data.ndim != 1:
        raise ValueError("Fourier input must be a one-dimensional sequence.")
    if data.size == 0:
        raise ValueError("Fourier input must contain at least one sample.")
    if not np.all(np.isfinite(data)):
        raise ValueError("Fourier input must contain only finite values.")

    size = data.size
    direction = 1.0 if inverse else -1.0
    scale = 1.0 / size if inverse else 1.0
    transformed = np.empty(size, dtype=complex)

    for frequency_index in range(size):
        total = 0j
        for sample_index, sample in enumerate(data):
            angle = direction * 2.0 * math.pi * frequency_index * sample_index / size
            total += sample * complex(math.cos(angle), math.sin(angle))
        transformed[frequency_index] = total * scale
    return transformed


@dataclass(frozen=True)
class FourierSpectrum:
    coefficients: np.ndarray
    sampling_frequency: float

    def __post_init__(self):
        coefficients = np.asarray(self.coefficients, dtype=complex)
        if coefficients.ndim != 1 or coefficients.size == 0:
            raise ValueError("A Fourier spectrum must contain at least one coefficient.")
        if not np.all(np.isfinite(coefficients)):
            raise ValueError("Fourier coefficients must be finite.")

        sampling_frequency = float(self.sampling_frequency)
        if not math.isfinite(sampling_frequency) or sampling_frequency <= 0:
            raise ValueError("Sampling frequency must be a finite value greater than zero.")

        object.__setattr__(self, "coefficients", coefficients.copy())
        object.__setattr__(self, "sampling_frequency", sampling_frequency)

    @property
    def frequencies(self):
        size = self.coefficients.size
        bin_width = self.sampling_frequency / size
        return np.asarray([
            index * bin_width if index < (size + 1) // 2
            else (index - size) * bin_width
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


def compute_dft(signal, sampling_frequency):
    """Return the two-sided DFT spectrum of a Signal's ordered samples."""
    if not isinstance(signal, Signal):
        raise TypeError("DFT input must be a Signal.")
    coefficients = fourier_transform(signal.samples)
    return FourierSpectrum(coefficients, sampling_frequency)


def compute_idft(spectrum, name="IDFT Reconstructed", alias="R"):
    """Reconstruct a real-valued Signal from a complete Fourier spectrum."""
    if not isinstance(spectrum, FourierSpectrum):
        raise TypeError("IDFT input must be a FourierSpectrum.")
    values = fourier_transform(spectrum.coefficients, inverse=True)
    tolerance = max(1e-10, float(np.max(np.abs(values))) * 1e-10)
    if np.any(np.abs(values.imag) > tolerance):
        raise ValueError(
            "The supplied spectrum does not reconstruct a real-valued signal."
        )
    return Signal(
        indices=np.arange(values.size, dtype=int).tolist(),
        samples=values.real.tolist(),
        name=name,
        alias=alias,
        fs=spectrum.sampling_frequency
    )


def read_amplitude_phase_file(file_path, sampling_frequency):
    """Read one amplitude/phase-radians pair per row into a Fourier spectrum."""
    amplitudes = []
    phases = []
    with open(file_path, "r", encoding="utf-8-sig") as file:
        for line_number, line in enumerate(file, start=1):
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            parts = stripped.replace(",", " ").split()
            if len(parts) != 2:
                raise ValueError(
                    f"Expected amplitude and phase on line {line_number}."
                )
            try:
                amplitude = float(parts[0].rstrip("fF"))
                phase = float(parts[1].rstrip("fF"))
            except ValueError as exc:
                raise ValueError(
                    f"Invalid amplitude or phase on line {line_number}."
                ) from exc
            if not math.isfinite(amplitude) or amplitude < 0:
                raise ValueError(
                    f"Amplitude on line {line_number} must be finite and non-negative."
                )
            if not math.isfinite(phase):
                raise ValueError(f"Phase on line {line_number} must be finite.")
            amplitudes.append(amplitude)
            phases.append(phase)

    if not amplitudes:
        raise ValueError("The spectrum file contains no amplitude/phase pairs.")
    coefficients = np.asarray([
        amplitude * complex(math.cos(phase), math.sin(phase))
        for amplitude, phase in zip(amplitudes, phases)
    ])
    return FourierSpectrum(coefficients, sampling_frequency)


__all__ = [
    "FourierSpectrum",
    "compute_dft",
    "compute_idft",
    "fourier_transform",
    "read_amplitude_phase_file",
]
