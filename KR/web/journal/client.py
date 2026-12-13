import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from django.conf import settings


class APIError(Exception):
    def __init__(self, status):
        self.status = status
        super().__init__(f"Tickets API status {status}")


def request_api(path, method="GET", payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {"Authorization": f"Bearer {settings.SERVICE_TOKEN}"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = Request(f"{settings.API_URL}{path}", data=data, headers=headers, method=method)
    try:
        with urlopen(request, timeout=4) as response:
            return json.load(response)
    except HTTPError as exc:
        exc.close()
        raise APIError(exc.code) from exc
    except (URLError, OSError, ValueError) as exc:
        raise APIError(503) from exc
