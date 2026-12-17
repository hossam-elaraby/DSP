import numpy as np
import pytest

from algorithm.filtering import design_fir, filter_signal
from algorithm.correlation import direct_correlation, time_delay, classify_signal, classify_from_folders
from signal_model import Signal, write_signal_to_file, read_signal_from_file


@pytest.mark.parametrize('kind', ['Low Pass', 'High Pass', 'Band Pass', 'Band Stop'])
@pytest.mark.parametrize('attenuation,window', [(20,'rectangular'), (40,'hann'), (50,'hamming'), (70,'blackman')])
def test_filter_methods(kind, attenuation, window):
    source = Signal(range(-2, 4), [1, 3, -2, 0, 4, 1])
    result = filter_signal(source, filter_type=kind, fs=8000, f1=1500, f2=2500, transition=500, stop_attenuation=attenuation)
    h = result.filter_coefficients
    assert h.window == window
    assert h.n_samples % 2 == 1
    assert h.min_index == -h.max_index
    np.testing.assert_array_equal(h.samples, h.samples[::-1])
    np.testing.assert_allclose(result.direct_result.samples, result.fast_result.samples, atol=1e-10)
    assert result.n_samples == source.n_samples + h.n_samples - 1
    assert result.min_index == source.min_index + h.min_index
    np.testing.assert_allclose(result.samples, np.convolve(source.samples, h.samples), atol=1e-12)


def test_correlation_and_delay():
    x = Signal(range(5), [1, 2, -1, 0, 3])
    y = Signal(range(5), np.roll(x.samples, 2))
    np.testing.assert_allclose(direct_correlation(x,y).samples, [2/15, 3/15, 1, 3/15, 2/15])
    np.testing.assert_allclose(direct_correlation(x,y,False).samples, [0.4,0.6,3,0.6,0.4])
    r = time_delay(x,y,10)
    assert r.delay_samples == 2
    assert r.delay_seconds == 0.2
    reverse = time_delay(y,x,10)
    assert reverse.delay_samples == 3
    assert reverse.signed_delay_samples == -2


def test_classification(tmp_path):
    x = Signal(range(5), [1, 2, -1, 0, 3])
    y = Signal(range(5), np.roll(x.samples, 2))
    z = Signal(range(5), [1, 1, 1, 1, 1])
    label,a,b = classify_signal(y,[x,y],[z])
    assert label == 'Class A' and a == pytest.approx(1) and a > b
    class_a = tmp_path / 'A'
    class_b = tmp_path / 'B'
    class_a.mkdir()
    class_b.mkdir()
    write_signal_to_file(x, class_a / 'a.txt')
    (class_a / 'b.txt').write_text('\n'.join(map(str,y.samples)))
    write_signal_to_file(z, class_b / 'a.txt')
    assert classify_from_folders(y,class_a,class_b)[0] == 'Class A'
    assert classify_signal(z,[x,y],[z])[0] == 'Class B'


def test_coefficient_file(tmp_path):
    h = design_fir('Low Pass',8000,1500,50,500)
    path = tmp_path / 'coefficients.txt'
    write_signal_to_file(h,path)
    loaded = read_signal_from_file(path)
    np.testing.assert_array_equal(h.indices,loaded.indices)
    np.testing.assert_allclose(h.samples,loaded.samples,atol=5.1e-7)
