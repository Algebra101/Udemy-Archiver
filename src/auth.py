"""Session manager — loads cookies and validates authentication."""
import requests, browser_cookie3

class AuthenticationError(Exception):
    pass

def get_session(domain=".udemy.com") -> requests.Session:
    """Factory returning an authenticated session using browser cookies."""
    session = requests.Session()
    cj = browser_cookie3.chrome(domain_name=domain)
    session.cookies.update({c.name: c.value for c in cj})
    resp = session.get(f"https://www.udemy.com/api-2.0/users/me/subscribed-courses/", timeout=10)
    if resp.status_code in (401, 403):
        raise AuthenticationError("Udemy authentication failed — please ensure you're logged in.")
    return session
