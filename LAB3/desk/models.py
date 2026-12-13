from django.db import models

class Ticket(models.Model):
    title = models.CharField("Тема обращения", max_length=100)
    author = models.CharField("Заявитель", max_length=60)
    created = models.DateTimeField(auto_now_add=True)
    closed = models.BooleanField(default=False)

    class Meta:
        ordering = ["-id"]
