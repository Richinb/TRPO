from django import forms


class TicketForm(forms.Form):
    title = forms.CharField(label="Тема обращения", max_length=100)
    author = forms.CharField(label="Заявитель", max_length=60)
