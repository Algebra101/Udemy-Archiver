"""Shared test fixtures."""
import pytest
import requests

@pytest.fixture
def dummy_session():
    session = requests.Session()
    session.headers.update({"User-Agent": "pytest-agent"})
    return session
