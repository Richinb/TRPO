from django.test import TestCase
from .models import Ticket

class JournalTests(TestCase):
    def test_create(self):
        r = self.client.post("/", {"title":"Принтер", "author":"Анна"}, follow=True)
        self.assertContains(r, "Принтер")
        self.assertFalse(Ticket.objects.get().closed)

    def test_empty(self):
        self.client.post("/", {"title":"  ", "author":"Анна"})
        self.assertEqual(Ticket.objects.count(), 0)

    def test_close(self):
        t = Ticket.objects.create(title="ПК", author="Дмитрий")
        url = f"/close/{t.pk}/"
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        t.refresh_from_db()
        self.assertTrue(t.closed)
        self.assertContains(self.client.get("/"), "Открыто заявок — 0")
