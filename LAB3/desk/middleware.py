"""Record HTTP requests in a log shared with the host."""
import logging
from datetime import datetime, timezone

access_log = logging.getLogger("desk.access")


class AccessLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        received_at = datetime.now(timezone.utc).isoformat(timespec="milliseconds")
        response = self.get_response(request)
        access_log.info(
            "%s %s %s %s %s",
            received_at,
            request.META.get("REMOTE_ADDR", "-"),
            request.method,
            repr(request.path),
            response.status_code,
        )
        return response
