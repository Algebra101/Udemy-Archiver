"""Central configuration: constants, URLs, and headers."""
UDEMY_BASE_URL = "https://www.udemy.com/api-2.0"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "application/json, text/plain, */*",
    "X-Requested-With": "XMLHttpRequest",
    "Referer": "https://www.udemy.com/"
}

TIMEOUT = 15
PAGINATION_PAGE_SIZE = 100
