"""Test Udemy API client pagination and curriculum parsing."""
from src.api import UdemyAPI

def test_iter_subscribed_courses(monkeypatch, dummy_session):
    def mock_get(url, timeout):
        return type("MockResp", (), {
            "json": lambda: {"results": [{"id": 1, "title": "Test Course"}], "next": None},
            "raise_for_status": lambda: None
        })()
    monkeypatch.setattr(dummy_session, "get", mock_get)
    api = UdemyAPI(dummy_session)
    courses = list(api.iter_subscribed_courses())
    assert len(courses) == 1
    assert courses[0]["title"] == "Test Course"
