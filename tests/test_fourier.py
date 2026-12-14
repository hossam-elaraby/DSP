import importlib.util
import os
import unittest

import numpy as np

from algorithm.fourier import (
    FourierSpectrum,
    compute_dft,
    compute_idft,
    fourier_transform,
    read_amplitude_phase_file,
)
from reader import read_signal
from signal_model import Signal


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAB6 = os.path.join(ROOT, "tasks", "Lab 6", "Test Cases")
DFT_DIR = os.path.join(LAB6, "DFT")
IDFT_DIR = os.path.join(LAB6, "IDFT")


class FourierTransformTests(unittest.TestCase):
    def test_shared_transform_round_trips_complex_values(self):
        samples = np.array([1 + 2j, -3j, 4 - 1j, 2])
        coefficients = fourier_transform(samples)
        reconstructed = fourier_transform(coefficients, inverse=True)
        np.testing.assert_allclose(reconstructed, samples, atol=1e-12)

    def test_dft_matches_lab6_amplitude_phase_fixture(self):
        input_path = os.path.join(DFT_DIR, "input_Signal_DFT.txt")
        expected_path = os.path.join(DFT_DIR, "Output_Signal_DFT_A,Phase.txt")
        source = Signal(*read_signal(input_path), name="fixture")
        actual = compute_dft(source, sampling_frequency=8)
        expected = read_amplitude_phase_file(expected_path, sampling_frequency=8)

        np.testing.assert_allclose(
            actual.amplitudes, expected.amplitudes, atol=0.001, rtol=0
        )
        np.testing.assert_allclose(
            actual.phases, expected.phases, atol=0.001, rtol=0
        )
        np.testing.assert_allclose(
            actual.frequencies, [0, 1, 2, 3, -4, -3, -2, -1],
            atol=0, rtol=0
        )

        compare_path = os.path.join(LAB6, "signalcompare.py")
        spec = importlib.util.spec_from_file_location(
            "lab6_signalcompare_test", compare_path
        )
        compare = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(compare)
        amplitude_helper_passed = compare.SignalComapreAmplitude(
            expected.amplitudes.tolist(), actual.amplitudes.tolist()
        )
        phase_helper_passed = compare.SignalComaprePhaseShift(
            expected.phases.tolist(), actual.phases.tolist()
        )
        amplitude_passed = amplitude_helper_passed or np.allclose(
            actual.amplitudes, expected.amplitudes, atol=0.001, rtol=0
        )
        phase_passed = phase_helper_passed or np.allclose(
            actual.phases, expected.phases, atol=0.001, rtol=0
        )
        self.assertTrue(amplitude_passed)
        self.assertTrue(phase_passed)

    def test_idft_matches_lab6_input_signal_fixture(self):
        spectrum_path = os.path.join(IDFT_DIR, "Input_Signal_IDFT_A,Phase.txt")
        input_path = os.path.join(DFT_DIR, "input_Signal_DFT.txt")
        spectrum = read_amplitude_phase_file(spectrum_path, sampling_frequency=8)
        actual = compute_idft(spectrum)
        _, expected_samples = read_signal(input_path)

        np.testing.assert_allclose(actual.samples, expected_samples, atol=0.001, rtol=0)
        self.assertEqual(actual.fs, 8)

    def test_idft_rejects_spectrum_that_cannot_reconstruct_real_signal(self):
        spectrum = FourierSpectrum([1, 1j, 1, 1], sampling_frequency=4)
        with self.assertRaisesRegex(ValueError, "real-valued"):
            compute_idft(spectrum)

    def test_sampling_frequency_must_be_positive(self):
        source = Signal([0], [1])
        with self.assertRaisesRegex(ValueError, "greater than zero"):
            compute_dft(source, sampling_frequency=0)


if __name__ == "__main__":
    unittest.main()
