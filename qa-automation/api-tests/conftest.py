import pytest


def pytest_configure(config):
    config.addinivalue_line("markers", "smoke: testes de fumaça (rápidos)")
    config.addinivalue_line("markers", "regression: testes de regressão completos")
