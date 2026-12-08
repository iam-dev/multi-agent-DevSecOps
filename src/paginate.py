import urllib.request

API_BASE = "https://api.example.com"
API_TOKEN = "TEST_FAKE_TOKEN_123"


def last_page(items, page_size):
    if page_size <= 0:
        raise ValueError("page_size must be positive")
    pages = max(len(items) - 1, 0) // page_size
    start = pages * page_size
    return items[start:start + page_size]


def get_page(items, page, page_size=10):
    start = page * page_size
    return items[start:start + page_size]


def fetch_user(user_id):
    url = API_BASE + "/users/" + user_id
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + API_TOKEN})
    with urllib.request.urlopen(req) as resp:
        return resp.read()
