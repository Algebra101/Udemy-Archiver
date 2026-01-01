"""Udemy API client for course discovery and curriculum traversal."""
import requests
from src.config import UDEMY_BASE_URL, HEADERS, TIMEOUT, PAGINATION_PAGE_SIZE

class UdemyAPI:
    def __init__(self, session: requests.Session):
        self.session = session
        self.session.headers.update(HEADERS)

    def iter_subscribed_courses(self):
        """Generator yielding all subscribed courses (handles pagination)."""
        url = f"{UDEMY_BASE_URL}/users/me/subscribed-courses/?page_size={PAGINATION_PAGE_SIZE}"
        while url:
            res = self.session.get(url, timeout=TIMEOUT)
            res.raise_for_status()
            data = res.json()
            for course in data.get("results", []):
                yield course
            url = data.get("next")

    def get_curriculum(self, course_id: int):
        """Returns parsed curriculum grouped by chapters and lectures."""
        url = f"{UDEMY_BASE_URL}/courses/{course_id}/curriculum-items/"
        res = self.session.get(url, timeout=TIMEOUT)
        res.raise_for_status()
        items = res.json().get("results", [])
        curriculum, current_chapter = [], "General"

        for item in items:
            cls = item.get("_class")
            if cls == "chapter":
                current_chapter = item["title"]
            elif cls == "lecture":
                asset = item.get("asset") or {}
                curriculum.append({"chapter": current_chapter, "asset": asset})
        return curriculum
