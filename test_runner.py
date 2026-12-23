import os
from pathlib import Path
from fractions import Fraction
import io
import importlib.util
from contextlib import redirect_stdout
import numpy as np

from reader import read_signal, find_file_ci
from signal_model import Signal
from algorithm.addition import add_signals
from algorithm.subtraction import subtract_signals
from algorithm.multiplication import multiply_by_constant
from algorithm.shifting import delay_or_advance
from algorithm.folding import fold_signal
from algorithm.quantization import quantize_signal
from algorithm.moving_average import moving_average
from algorithm.sharpening import first_derivative, second_derivative
from algorithm.convolution import convolve_signals
from algorithm.fourier import compute_dft, compute_idft, read_amplitude_phase_file
from algorithm.filtering import design_fir, direct_filtering, fast_filtering
from algorithm.correlation import direct_correlation, time_delay, read_template, classify_from_folders

TASK_SUBPATH = ("tasks", "Lab 1", "Task 1 testcases and testing functions")
TEST_SCRIPT = "DSP Task TEST functions.py"

LAB5_MA_DIR = "Moving Average testcases"
LAB5_DERIV_DIR = "Derivative testcases"
LAB5_CONV_DIR = "Convolution testcases"

COMPARE_FUNC_NAMES = ("SignalSamplesAreEqual", "Compare_Signals", "SignalCompare")
LAB5_TOL = 0.01

def _error(name, message):
    return [{"name": name, "passed": False, "message": message,
             "result_signal": None, "s1": None, "s2": None}]


def get_task_dir():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(base_dir, *TASK_SUBPATH)
    if os.path.isdir(candidate):
        return candidate
    for root, _dirs, files in os.walk(base_dir):
        if any(f.lower() == TEST_SCRIPT.lower() for f in files):
            return root
    return ""


def _run_cases(mod, s1, s2):
    tests = [
        ("Addition (Signal1 + Signal2 -> add.txt)",
         lambda: add_signals([s1, s2]),
         lambda r: mod.AddSignalSamplesAreEqual("Signal1.txt", "Signal2.txt", r.indices.tolist(), r.samples.tolist())),
        ("Subtraction (Signal1 - Signal2 -> subtract.txt)",
         lambda: subtract_signals(s1, s2),
         lambda r: mod.SubSignalSamplesAreEqual("Signal1.txt", "Signal2.txt", r.indices.tolist(), r.samples.tolist())),
        ("Multiplication (Signal1 * 5 -> mul5.txt)",
         lambda: multiply_by_constant(s1, 5),
         lambda r: mod.MultiplySignalByConst(5, r.indices.tolist(), r.samples.tolist())),
        # test "3" means x(n+3) = advance;  our k<0 = advance
        ("Advance 3 (Shift_value=3 -> advance3.txt)",
         lambda: delay_or_advance(s1, -3),
         lambda r: mod.ShiftSignalByConst(3, r.indices.tolist(), r.samples.tolist())),
        ("Delay 3 (Shift_value=-3 -> delay3.txt)",
         lambda: delay_or_advance(s1, 3),
         lambda r: mod.ShiftSignalByConst(-3, r.indices.tolist(), r.samples.tolist())),
        ("Folding (x(-n) -> folding.txt)",
         lambda: fold_signal(s1),
         lambda r: mod.Folding(r.indices.tolist(), r.samples.tolist())),
    ]

    results = []
    for test_name, calc_func, test_func in tests:
        try:
            res_signal = calc_func()
            buf = io.StringIO()
            with redirect_stdout(buf):
                test_func(res_signal)
            out = buf.getvalue().strip()
            results.append({
                "name": test_name,
                "passed": "passed successfully" in out.lower(),
                "message": out,
                "result_signal": res_signal,
                "s1": s1,
                "s2": s2,
            })
        except Exception as e:
            results.append({
                "name": test_name,
                "passed": False,
                "message": f"Error: {e}",
                "result_signal": None,
                "s1": s1,
                "s2": s2,
            })
    return results


def run_lab1_tests():
    task_dir = get_task_dir()
    if not task_dir:
        return _error("Environment", "Task testcases directory not found.")

    s1_path = find_file_ci(task_dir, "Signal1.txt")
    s2_path = find_file_ci(task_dir, "Signal2.txt")
    script = find_file_ci(task_dir, TEST_SCRIPT)
    if not s1_path or not s2_path:
        return _error("Files", "Signal1.txt or Signal2.txt not found.")
    if not script:
        return _error("Files", f"'{TEST_SCRIPT}' not found.")

    s1 = Signal(*read_signal(s1_path), name="Signal1", alias="X")
    s2 = Signal(*read_signal(s2_path), name="Signal2", alias="Y")

    orig_dir = os.getcwd()
    try:
        # the test script opens add.txt, mul5.txt ... relative to the cwd
        os.chdir(task_dir)
        spec = importlib.util.spec_from_file_location("test_funcs", script)
        mod = importlib.util.module_from_spec(spec)
        mod.__dict__["indicies"] = []   # the script calls its checks once at import time
        mod.__dict__["samples"] = []
        with redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
        return _run_cases(mod, s1, s2)
    except Exception as e:
        return _error("Loader", f"Error loading test functions: {e}")
    finally:
        os.chdir(orig_dir)


def run_lab3_tests():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    lab3_dir = os.path.join(base_dir, "tasks", "Lab 3")
    if not os.path.isdir(lab3_dir):
        return _error("Environment", "Lab 3 directory not found.")

    results = []
    orig_dir = os.getcwd()

    # Test 1: Bits = 3
    t1_dir = os.path.join(lab3_dir, "Test 1")
    t1_input = find_file_ci(t1_dir, "Quan1_input.txt")
    t1_out = find_file_ci(t1_dir, "Quan1_Out.txt")
    t1_script = find_file_ci(t1_dir, "QuanTest1.py")
    if t1_input and t1_out and t1_script:
        try:
            s1 = Signal(*read_signal(t1_input), name="Quan1_Input", alias="X")
            res_signal = quantize_signal(s1, mode="bits", num_bits=3)
            os.chdir(t1_dir)
            spec = importlib.util.spec_from_file_location("quan_test1", t1_script)
            mod1 = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod1)

            buf = io.StringIO()
            with redirect_stdout(buf):
                mod1.QuantizationTest1(
                    t1_out,
                    res_signal.quantization_data["encoded_values"],
                    res_signal.quantization_data["quantized_values"]
                )
            out = buf.getvalue().strip()
            results.append({
                "name": "Lab 3 - Test 1 (Bits = 3 -> Quan1_Out.txt)",
                "passed": "passed successfully" in out.lower(),
                "message": out,
                "result_signal": res_signal,
                "s1": s1,
                "s2": None,
            })
        except Exception as e:
            results.append({
                "name": "Lab 3 - Test 1 (Bits = 3 -> Quan1_Out.txt)",
                "passed": False,
                "message": f"Error: {e}",
                "result_signal": None,
                "s1": None,
                "s2": None,
            })
        finally:
            os.chdir(orig_dir)
    else:
        results.append({
            "name": "Lab 3 - Test 1",
            "passed": False,
            "message": "Test 1 files not found.",
            "result_signal": None,
            "s1": None,
            "s2": None,
        })

    # Test 2: Levels = 4
    t2_dir = os.path.join(lab3_dir, "Test 2")
    t2_input = find_file_ci(t2_dir, "Quan2_input.txt")
    t2_out = find_file_ci(t2_dir, "Quan2_Out.txt")
    t2_script = find_file_ci(t2_dir, "QuanTest2.py")
    if t2_input and t2_out and t2_script:
        try:
            s2 = Signal(*read_signal(t2_input), name="Quan2_Input", alias="X")
            res_signal2 = quantize_signal(s2, mode="levels", num_levels=4)
            os.chdir(t2_dir)
            spec2 = importlib.util.spec_from_file_location("quan_test2", t2_script)
            mod2 = importlib.util.module_from_spec(spec2)
            spec2.loader.exec_module(mod2)

            buf = io.StringIO()
            with redirect_stdout(buf):
                mod2.QuantizationTest2(
                    t2_out,
                    res_signal2.quantization_data["interval_indices"],
                    res_signal2.quantization_data["encoded_values"],
                    res_signal2.quantization_data["quantized_values"],
                    res_signal2.quantization_data["error_values"]
                )
            out = buf.getvalue().strip()
            results.append({
                "name": "Lab 3 - Test 2 (Levels = 4 -> Quan2_Out.txt)",
                "passed": "passed successfully" in out.lower(),
                "message": out,
                "result_signal": res_signal2,
                "s1": s2,
                "s2": None,
            })
        except Exception as e:
            results.append({
                "name": "Lab 3 - Test 2 (Levels = 4 -> Quan2_Out.txt)",
                "passed": False,
                "message": f"Error: {e}",
                "result_signal": None,
                "s1": None,
                "s2": None,
            })
        finally:
            os.chdir(orig_dir)
    else:
        results.append({
            "name": "Lab 3 - Test 2",
            "passed": False,
            "message": "Test 2 files not found.",
            "result_signal": None,
            "s1": None,
            "s2": None,
        })

    return results

def _load_compare_func():
    """Reuse the compare function from the earlier tasks (Lab 1 test script).
    Returns a callable (expected_file, indices, samples) or None if not found."""
    task_dir = get_task_dir()
    script = find_file_ci(task_dir, TEST_SCRIPT) if task_dir else None
    if not script:
        return None
    orig_dir = os.getcwd()
    try:
        os.chdir(task_dir)
        spec = importlib.util.spec_from_file_location("lab5_compare_funcs", script)
        mod = importlib.util.module_from_spec(spec)
        mod.__dict__["indicies"] = []
        mod.__dict__["samples"] = []
        with redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
        for fname in COMPARE_FUNC_NAMES:
            func = getattr(mod, fname, None)
            if callable(func):
                return func
    except Exception:
        pass
    finally:
        os.chdir(orig_dir)
    return None


def _local_compare(expected_path, res):
    """Fallback when no compare function is available: length + indices + values."""
    exp = Signal(*read_signal(expected_path))
    if exp.n_samples != res.n_samples:
        return False, f"Length mismatch: got {res.n_samples}, expected {exp.n_samples}"
    if not np.array_equal(exp.indices, res.indices):
        return False, "Index mismatch"
    diff = np.abs(exp.samples - res.samples)
    if np.any(diff > LAB5_TOL):
        i = int(np.argmax(diff))
        return False, (f"Value mismatch at n={int(res.indices[i])}: "
                       f"got {res.samples[i]:.4f}, expected {exp.samples[i]:.4f}")
    return True, "Test case passed successfully"


def _compare_result(compare_func, expected_path, res):
    if compare_func is not None:
        try:
            buf = io.StringIO()
            with redirect_stdout(buf):
                compare_func(expected_path, res.indices.tolist(), res.samples.tolist())
            out = buf.getvalue().strip()
            if out:
                return "passed successfully" in out.lower(), out
        except Exception:
            pass
    return _local_compare(expected_path, res)


def run_lab5_tests():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    lab5_dir = os.path.join(base_dir, "tasks", "Lab 5")
    if not os.path.isdir(lab5_dir):
        return _error("Environment", "Lab 5 directory not found.")

    # test cases live in tasks/Lab 5/testcases/<sub-task folder>
    cases_dir = os.path.join(lab5_dir, "testcases")
    if not os.path.isdir(cases_dir):
        cases_dir = lab5_dir

    ma_dir = os.path.join(cases_dir, LAB5_MA_DIR)
    dv_dir = os.path.join(cases_dir, LAB5_DERIV_DIR)
    cv_dir = os.path.join(cases_dir, LAB5_CONV_DIR)
    compare_func = _load_compare_func()

    def read(folder, fname, name, alias):
        path = find_file_ci(folder, fname)
        if not path:
            raise FileNotFoundError(f"{fname} not found")
        return Signal(*read_signal(path), name=name, alias=alias)

    def expected(folder, fname):
        path = find_file_ci(folder, fname)
        if not path:
            raise FileNotFoundError(f"{fname} not found")
        return path

    # (name, folder, input1, input2, expected file, calc function)
    # "Signal2" in the name makes the GUI also plot s2 (same rule as Lab 1).
    tests = [
        ("Moving Average (window = 3 -> MovingAvg_out1.txt)", ma_dir,
         "MovingAvg_input.txt", None, "MovingAvg_out1.txt",
         lambda a, b: moving_average(a, 3)),
        ("Moving Average (window = 5 -> MovingAvg_out2.txt)", ma_dir,
         "MovingAvg_input.txt", None, "MovingAvg_out2.txt",
         lambda a, b: moving_average(a, 5)),
        ("First Derivative (-> 1st_derivative_out.txt)", dv_dir,
         "Derivative_input.txt", None, "1st_derivative_out.txt",
         lambda a, b: first_derivative(a)),
        ("Second Derivative (-> 2nd_derivative_out.txt)", dv_dir,
         "Derivative_input.txt", None, "2nd_derivative_out.txt",
         lambda a, b: second_derivative(a)),
        ("Convolution (Signal1 * Signal2 -> Conv_output.txt)", cv_dir,
         "Signal 1.txt", "Signal 2.txt", "Conv_output.txt",
         lambda a, b: convolve_signals(a, b)),
    ]

    results = []
    for test_name, folder, f1, f2, f_exp, calc_func in tests:
        s1 = s2 = None
        try:
            s1 = read(folder, f1, "Signal1" if f2 else "Input", "X")
            s2 = read(folder, f2, "Signal2", "Y") if f2 else None
            res_signal = calc_func(s1, s2)
            passed, msg = _compare_result(compare_func, expected(folder, f_exp), res_signal)
            results.append({
                "name": test_name,
                "passed": passed,
                "message": msg,
                "result_signal": res_signal,
                "s1": s1,
                "s2": s2,
            })
        except Exception as e:
            results.append({
                "name": test_name,
                "passed": False,
                "message": f"Error: {e}",
                "result_signal": None,
                "s1": s1,
                "s2": s2,
            })
    return results


def run_lab6_tests():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    cases_dir = os.path.join(base_dir, "tasks", "Lab 6", "Test Cases")
    dft_dir = os.path.join(cases_dir, "DFT")
    idft_dir = os.path.join(cases_dir, "IDFT")
    input_dft = find_file_ci(dft_dir, "input_Signal_DFT.txt")
    expected_dft = find_file_ci(dft_dir, "Output_Signal_DFT_A,Phase.txt")
    input_idft = find_file_ci(idft_dir, "Input_Signal_IDFT_A,Phase.txt")
    compare_script = find_file_ci(cases_dir, "signalcompare.py")
    if not all((input_dft, expected_dft, input_idft)):
        return _error("Lab 6 Files", "One or more DFT/IDFT testcase files are missing.")

    compare_module = None
    if compare_script:
        try:
            spec = importlib.util.spec_from_file_location(
                "lab6_signalcompare", compare_script
            )
            compare_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(compare_module)
        except Exception as exc:
            compare_module = None
            compare_error = f"Could not load signalcompare.py: {exc}"
        else:
            compare_error = ""
    else:
        compare_error = "signalcompare.py not found; used numeric tolerance checks."

    sampling_frequency = 8.0
    results = []
    try:
        source = Signal(*read_signal(input_dft), name="DFT Input", alias="X")
        source.fs = sampling_frequency
        spectrum = compute_dft(source, sampling_frequency)
        expected_spectrum = read_amplitude_phase_file(
            expected_dft, sampling_frequency
        )
        amplitude_close = (
            spectrum.coefficients.size == expected_spectrum.coefficients.size
            and np.allclose(
                spectrum.amplitudes, expected_spectrum.amplitudes,
                atol=0.001, rtol=0.0
            )
        )
        phase_close = (
            spectrum.coefficients.size == expected_spectrum.coefficients.size
            and np.allclose(
                spectrum.phases, expected_spectrum.phases,
                atol=0.001, rtol=0.0
            )
        )
        amplitude_helper_passed = None
        phase_helper_passed = None
        if compare_module is not None:
            amplitude_helper = getattr(
                compare_module, "SignalComapreAmplitude", None
            )
            phase_helper = getattr(
                compare_module, "SignalComaprePhaseShift", None
            )
            if callable(amplitude_helper):
                amplitude_helper_passed = bool(amplitude_helper(
                    expected_spectrum.amplitudes.tolist(),
                    spectrum.amplitudes.tolist()
                ))
            if callable(phase_helper):
                phase_helper_passed = bool(phase_helper(
                    expected_spectrum.phases.tolist(),
                    spectrum.phases.tolist()
                ))

        dft_passed = amplitude_close and phase_close
        dft_message = (
            "DFT amplitude and phase match the testcase within 0.001."
            if dft_passed else
            "DFT amplitude or phase differs from the testcase by more than 0.001."
        )
        if amplitude_helper_passed is False and amplitude_close:
            dft_message += (
                " signalcompare.py rejected amplitude rounding because it also "
                "requires exact float equality."
            )
        elif compare_error:
            dft_message += f" {compare_error}"
        if phase_helper_passed is False and phase_close:
            dft_message += " The provided phase helper uses rounded comparisons."
        results.append({
            "name": "Lab 6 - DFT amplitude and phase",
            "passed": dft_passed,
            "message": dft_message,
            "result_signal": None,
            "s1": source,
            "s2": None,
        })
    except Exception as exc:
        results.append({
            "name": "Lab 6 - DFT amplitude and phase",
            "passed": False,
            "message": f"Error: {exc}",
            "result_signal": None,
            "s1": None,
            "s2": None,
        })

    try:
        expected_signal = Signal(
            *read_signal(input_dft), name="IDFT Expected", alias="X"
        )
        expected_signal.fs = sampling_frequency
        idft_spectrum = read_amplitude_phase_file(
            input_idft, sampling_frequency
        )
        reconstructed = compute_idft(idft_spectrum)
        idft_passed = (
            expected_signal.n_samples == reconstructed.n_samples
            and np.allclose(
                expected_signal.samples, reconstructed.samples,
                atol=0.001, rtol=0.0
            )
        )
        message = (
            "IDFT reconstruction matches the input signal within 0.001."
            if idft_passed else
            "IDFT reconstruction differs from the input signal by more than 0.001."
        )
        if compare_error:
            message += f" {compare_error}"
        results.append({
            "name": "Lab 6 - IDFT reconstruction",
            "passed": idft_passed,
            "message": message,
            "result_signal": reconstructed,
            "s1": expected_signal,
            "s2": None,
        })
    except Exception as exc:
        results.append({
            "name": "Lab 6 - IDFT reconstruction",
            "passed": False,
            "message": f"Error: {exc}",
            "result_signal": None,
            "s1": None,
            "s2": None,
        })
    return results


TASKS_DIR = Path(__file__).resolve().parent / 'tasks'
CORRELATION_DIR = TASKS_DIR / 'Lab 7' / 'Correlation Task Files'
FIR_DIR = TASKS_DIR / 'Lab 8' / 'FIR test cases'


def _fixture_signal(path, alias='X'):
    return Signal(*read_signal(path), name=Path(path).stem, alias=alias)


def _test_result(name, passed, message, result=None, s1=None, s2=None):
    return dict(name=name, passed=bool(passed), message=message,
                result_signal=result, s1=s1, s2=s2)


def _compare_fixture(name, actual, expected_path, s1=None, s2=None):
    expected = _fixture_signal(expected_path, 'E')
    if actual.n_samples != expected.n_samples:
        passed = False
        message = f'Length mismatch: {actual.n_samples} vs {expected.n_samples}'
    elif not np.array_equal(actual.indices, expected.indices):
        passed = False
        message = 'Sample indices differ.'
    else:
        error = float(np.max(np.abs(actual.samples - expected.samples)))
        passed = error < 0.01
        message = f'{Path(expected_path).name}: max absolute error {error:.8g}; tolerance < 0.01.'
    return _test_result(name, passed, message, actual, s1, s2)


def _run_case(name, func):
    try:
        return func()
    except Exception as exc:
        return _test_result(name, False, f'Error: {exc}')


def run_correlation_tests():
    def correlation_case():
        name = 'Correlation - Direct normalized'
        folder = CORRELATION_DIR / 'Point1 Correlation'

        a = _fixture_signal(folder / 'Corr_input signal1.txt', 'X')
        b = _fixture_signal(folder / 'Corr_input signal2.txt', 'Y')
        result = direct_correlation(a, b)
        expected_path = folder / 'CorrOutput.txt'

        # Check the length before calling the supplied comparison script.
        expected = _fixture_signal(expected_path, 'E')
        if result.n_samples != expected.n_samples:
            message = f'Length mismatch: {result.n_samples} vs {expected.n_samples}'
            return _test_result(name, False, message, result, a, b)

        spec = importlib.util.spec_from_file_location(
            'lab7_compare', folder / 'CompareSignal.py'
        )
        compare_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(compare_module)

        output = io.StringIO()
        with redirect_stdout(output):
            compare_module.Compare_Signals(
                str(expected_path),
                result.indices.tolist(),
                result.samples.tolist(),
            )

        message = output.getvalue().strip()
        passed = 'Correlation Test case passed successfully' in message.splitlines()
        return _test_result(name, passed, message, result, a, b)
    def delay_case():
        folder = CORRELATION_DIR / 'Point2 Time analysis'
        a = _fixture_signal(folder / 'TD_input signal1.txt', 'X')
        b = _fixture_signal(folder / 'TD_input signal2.txt', 'Y')
        spec = [line.split('=', 1)[1].strip() for line in (folder / 'Fs and expected output.txt').read_text().splitlines() if '=' in line]
        fs, expected = float(spec[0]), float(Fraction(spec[1]))
        result = time_delay(a, b, fs)
        passed = np.isclose(result.delay_seconds, expected, atol=1e-12, rtol=0)
        message = f'Fs={fs:g} Hz; peak lag={result.peak_index}; delay={result.delay_seconds:g} s; expected={expected:g} s.'
        return _test_result('Correlation - Time delay', passed, message, result, a, b)

    def classification_case(filename):
        folder = CORRELATION_DIR / 'point3 Files'
        target = read_template(folder / 'Test Signals' / filename)
        folders = [folder / 'Class 1', folder / 'Class 2']
        scores = []
        for class_folder in folders:
            maxima = []
            for path in sorted(class_folder.glob('*.txt')):
                template = np.loadtxt(path)
                x = np.asarray(target.samples)
                norm = np.linalg.norm(x) * np.linalg.norm(template)
                maxima.append(max(np.dot(x, np.roll(template, -k)) / norm for k in range(len(x))))
            scores.append(float(np.mean(maxima)))
        expected = 'Class A' if scores[0] > scores[1] else 'Class B' if scores[1] > scores[0] else 'Tie'
        label, a, b = classify_from_folders(target, *folders)
        passed = label == expected and np.allclose([a, b], scores, atol=1e-12, rtol=0)
        movement = {'Class A': 'Class 1 / down', 'Class B': 'Class 2 / up', 'Tie': 'Tie'}
        message = f'{movement[label]}; A={a:.9f}, B={b:.9f}; reference={movement[expected]} (independent correlation calculation; no official label supplied).'
        return _test_result(f'Correlation - Classification {filename}', passed, message, s1=target)

    results = [_run_case('Correlation - Direct normalized', correlation_case),
               _run_case('Correlation - Time delay', delay_case)]
    for filename in ('Test1.txt', 'Test2.txt'):
        results.append(_run_case(f'Correlation - Classification {filename}', lambda filename=filename: classification_case(filename)))
    return results


def _fir_spec(path):
    spec = {key.strip().lower(): value.strip() for key, value in (line.split('=', 1) for line in path.read_text().splitlines() if '=' in line)}
    return dict(filter_type=spec['filtertype'].title(), fs=float(spec['fs']),
                f1=float(spec.get('fc', spec.get('f1'))),
                f2=float(spec['f2']) if 'f2' in spec else None,
                stop_attenuation=float(spec['stopbandattenuation']),
                transition=float(spec['transitionband']))


def run_fir_tests():
    def run_case(number, expected_file, method, name):
        folder = FIR_DIR / f'Testcase {number}'
        spec = _fir_spec(folder / 'Filter Specifications.txt')
        h = design_fir(**spec)
        if method == 'Coefficients':
            result = _compare_fixture(name, h, folder / expected_file)
            symmetric = h.n_samples % 2 == 1 and np.array_equal(h.samples, h.samples[::-1]) and np.array_equal(h.indices, -h.indices[::-1])
            result['passed'] = result['passed'] and symmetric
            result['message'] += f' Odd length and symmetry: {"OK" if symmetric else "FAILED"}.'
            return result
        source = _fixture_signal(folder / 'ecg400.txt')
        source.fs = spec['fs']
        actual = direct_filtering(source, h) if method == 'Direct' else fast_filtering(source, h, spec['fs'])
        return _compare_fixture(name, actual, folder / expected_file, source, h)

    results = []
    files = [('Low Pass', 'LPFCoefficients.txt', 'ecg_low_pass_filtered.txt'),
             ('High Pass', 'HPFCoefficients.txt', 'ecg_high_pass_filtered.txt'),
             ('Band Pass', 'BPFCoefficients.txt', 'ecg_band_pass_filtered.txt'),
             ('Band Stop', 'BSFCoefficients.txt', 'ecg_band_stop_filtered.txt')]
    for i, (kind, coefficients, filtered) in enumerate(files):
        for number, expected, method in ((2*i+1, coefficients, 'Coefficients'), (2*i+2, filtered, 'Direct'), (2*i+2, filtered, 'Frequency Domain')):
            name = f'FIR - Testcase {number} ({kind}, {method})'
            results.append(_run_case(name, lambda: run_case(number, expected, method, name)))
    return results


def run_all_lab_tests(lab='all'):
    suites = {'lab1': run_lab1_tests, 'lab3': run_lab3_tests,
              'lab5': run_lab5_tests, 'lab6': run_lab6_tests,
              'correlation': run_correlation_tests, 'fir': run_fir_tests}
    if lab == 'lab7':
        lab = 'correlation'
    elif lab == 'lab8':
        lab = 'fir'
    if lab == 'all':
        return [result for run in suites.values() for result in run()]
    if lab not in suites:
        return _error('Unknown suite', lab)
    return suites[lab]()


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('suite', nargs='?', default='all', choices=['all', 'lab1', 'lab3', 'lab5', 'lab6', 'lab7', 'lab8', 'correlation', 'fir'])
    results = run_all_lab_tests(parser.parse_args().suite)
    for result in results:
        print(f'[{"PASS" if result["passed"] else "FAIL"}] {result["name"]}: {result["message"]}')
    print(f'{sum(result["passed"] for result in results)}/{len(results)} passed')
    raise SystemExit(0 if all(result['passed'] for result in results) else 1)
