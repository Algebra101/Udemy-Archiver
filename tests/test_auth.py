"""Test auth session handling."""
import pytest
from src.auth import get_session, AuthenticationError

def test_get_session_fail(monkeypatch):
    def mock_get(*args, **kwargs):
        class MockResponse:
            status_code = 401
        return MockResponse()

    monkeypatch.setattr("requests.Session.get", mock_get)
    with pytest.raises(AuthenticationError):
        get_session()
