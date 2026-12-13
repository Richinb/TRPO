from datetime import datetime

from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods, require_safe

from .client import APIError, request_api
from .forms import TicketForm


def unavailable(request, form=None):
    return render(request, "index.html", {"unavailable": True, "form": form or TicketForm()}, status=503)


@require_safe
def health(request):
    try:
        request_api("/health/")
    except APIError:
        return JsonResponse({"status": "unavailable"}, status=503)
    return JsonResponse({"status": "ok"})


@require_http_methods(["GET", "POST"])
def index(request):
    form = TicketForm(request.POST if request.method == "POST" else None)
    if form.is_valid():
        try:
            request_api("/api/v1/tickets/", "POST", form.cleaned_data)
        except APIError as exc:
            if exc.status != 400:
                return unavailable(request, form)
            form.add_error(None, "Сервис отклонил введённые данные.")
        else:
            return redirect("index")
    status = request.GET.get("status", "all")
    if status not in {"all", "open", "closed"}:
        status = "all"
    try:
        data = request_api(f"/api/v1/tickets/?status={status}")
    except APIError:
        return unavailable(request, form)
    for ticket in data["tickets"]:
        ticket["created"] = datetime.fromisoformat(ticket["created"])
    return render(request, "index.html", {"form": form, "status": status, **data})


@require_http_methods(["POST"])
def close(request, pk):
    try:
        request_api(f"/api/v1/tickets/{pk}/close/", "PUT")
    except APIError as exc:
        if exc.status == 404:
            return render(request, "index.html", {"missing": True}, status=404)
        return unavailable(request)
    return redirect("index")
