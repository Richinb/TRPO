import json
from functools import wraps
from secrets import compare_digest

from django.conf import settings
from django.core.exceptions import RequestDataTooBig
from django.db import OperationalError
from django.db.models import Count, Q
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods, require_safe

from .forms import TicketForm
from .models import Ticket

MAX_TICKETS = 100


def internal_view(view):
    @wraps(view)
    def authenticated(request, *args, **kwargs):
        header = request.headers.get("Authorization", "").encode()
        expected = f"Bearer {settings.SERVICE_TOKEN}".encode()
        if not compare_digest(header, expected):
            return JsonResponse({"error": "authorization_required"}, status=401)
        try:
            return view(request, *args, **kwargs)
        except OperationalError:
            return JsonResponse({"error": "database_unavailable"}, status=503)

    return authenticated


def serialize(ticket):
    return {
        "id": ticket.pk,
        "title": ticket.title,
        "author": ticket.author,
        "created": ticket.created.isoformat(),
        "closed": ticket.closed,
    }


@require_safe
def health(request):
    try:
        Ticket.objects.exists()
    except OperationalError:
        return JsonResponse({"status": "unavailable"}, status=503)
    return JsonResponse({"status": "ok"})


@internal_view
@require_http_methods(["GET", "POST"])
def tickets(request):
    if request.method == "POST":
        return create(request)

    status = request.GET.get("status", "all")
    if status not in {"all", "open", "closed"}:
        return JsonResponse({"error": "invalid_status"}, status=400)
    records = Ticket.objects.all()
    counts = records.aggregate(total=Count("id"), open=Count("id", filter=Q(closed=False)))
    if status != "all":
        records = records.filter(closed=status == "closed")
    return JsonResponse({
        "tickets": [serialize(ticket) for ticket in records[:MAX_TICKETS]],
        "counts": {**counts, "closed": counts["total"] - counts["open"]},
        "limit": MAX_TICKETS,
    })


def create(request):
    if request.content_type != "application/json":
        return JsonResponse({"error": "expected_json"}, status=415)
    try:
        payload = json.loads(request.body)
    except RequestDataTooBig:
        return JsonResponse({"error": "payload_too_large"}, status=413)
    except (ValueError, RecursionError):
        return JsonResponse({"error": "invalid_json"}, status=400)
    if not isinstance(payload, dict) or set(payload) != {"title", "author"}:
        return JsonResponse({"error": "invalid_payload"}, status=400)
    if any(not isinstance(value, str) for value in payload.values()):
        return JsonResponse({"error": "invalid_field_type"}, status=400)
    form = TicketForm(payload)
    if not form.is_valid():
        return JsonResponse({"error": "invalid_fields", "fields": form.errors}, status=400)
    return JsonResponse(serialize(Ticket.objects.create(**form.cleaned_data)), status=201)


@internal_view
@require_http_methods(["PUT"])
def close(request, pk):
    if pk > 9223372036854775807:
        return JsonResponse({"error": "ticket_not_found"}, status=404)
    if not Ticket.objects.filter(pk=pk).update(closed=True):
        return JsonResponse({"error": "ticket_not_found"}, status=404)
    return JsonResponse({"id": pk, "closed": True})
