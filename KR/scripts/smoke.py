"""Exercise the browser-facing routes through the real services."""
import http.cookiejar
import os
import re
from urllib.parse import urlencode
from urllib.request import HTTPCookieProcessor, Request, build_opener
from uuid import uuid4

base = f"http://127.0.0.1:{os.getenv('WEB_PORT', '8010')}"
browser = build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))


def fetch(path, fields=None):
    data = urlencode(fields).encode() if fields is not None else None
    with browser.open(Request(base + path, data=data), timeout=10) as response:
        assert response.status == 200
        return response.read().decode()


def token(html):
    return re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', html)[1]


title = f"Проверка API {uuid4().hex[:8]}"
html = fetch("/")
html = fetch("/", {"title": title, "author": "Тестовый пользователь", "csrfmiddlewaretoken": token(html)})
entry = next(candidate for candidate in re.findall(r'<article.*?</article>', html, re.DOTALL) if title in candidate)
close_path = re.search(r'action="(/tickets/\d+/close/)"', entry)[1]
print("PASS: создание заявки через интерфейс и API")
assert title in fetch("/?status=open")
fetch(close_path, {"csrfmiddlewaretoken": token(entry)})
assert title not in fetch("/?status=open")
assert title in fetch("/?status=closed")
assert '"ok"' in fetch("/health/")
print("PASS: закрытие, фильтрация и готовность web → api → db")
