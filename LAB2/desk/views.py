from django.forms import ModelForm
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Ticket


class TicketForm(ModelForm):
    class Meta:
        model = Ticket
        fields = ["title", "author"]


def index(request):
    data = request.POST if request.method == "POST" else None
    form = TicketForm(data)
    if form.is_valid():
        form.save()
        return redirect("index")
    return render(request, "index.html", {
        "form": form,
        "tickets": Ticket.objects.all(),
        "active": Ticket.objects.filter(closed=False).count(),
    })


@require_POST
def close(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk)
    ticket.closed = True
    ticket.save(update_fields=["closed"])
    return redirect("index")
