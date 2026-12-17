import pytest
from test_runner import run_correlation_tests, run_fir_tests


@pytest.fixture(scope='module')
def correlation_results():
    return run_correlation_tests()


@pytest.fixture(scope='module')
def fir_results():
    return run_fir_tests()


@pytest.mark.parametrize('index', range(4), ids=['direct', 'delay', 'test1', 'test2'])
def test_correlation_lab(index, correlation_results):
    result = correlation_results[index]
    assert result['passed'], result['message']


@pytest.mark.parametrize('index', range(12), ids=[f'{kind}-{method}' for kind in ['low-pass', 'high-pass', 'band-pass', 'band-stop'] for method in ['coefficients', 'direct', 'frequency-domain']])
def test_fir_lab(index, fir_results):
    result = fir_results[index]
    assert result['passed'], result['message']
