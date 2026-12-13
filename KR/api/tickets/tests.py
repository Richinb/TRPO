from django.conf import settings
from django.test import TestCase

from .models import Ticket


class TicketAPI(TestCase):
    endpoint = "/api/v1/tickets/"

    def setUp(self):
        self.headers = {"authorization": f"Bearer {settings.SERVICE_TOKEN}"}

    def create(self, title="Замена мыши"):
        return self.client.post(
            self.endpoint,
            {"title": title, "author": "Анна"},
            content_type="application/json",
            headers=self.headers,
        )

    def test_requires_service_token(self):
        self.assertEqual(self.client.get(self.endpoint).status_code, 401)

    def test_create_and_list(self):
        ticket = self.create("  Замена мыши  ")
        self.assertEqual(ticket.status_code, 201)
        self.assertEqual(ticket.json()["title"], "Замена мыши")
        self.assertFalse(ticket.json()["closed"])
        listed = self.client.get(self.endpoint, headers=self.headers).json()
        self.assertEqual(listed["tickets"], [ticket.json()])
        self.assertEqual(listed["counts"], {"total": 1, "open": 1, "closed": 0})

    def test_rejects_empty_and_long_title(self):
        self.assertEqual(self.create(" ").status_code, 400)
        self.assertEqual(self.create("а" * 101).status_code, 400)
        self.assertFalse(Ticket.objects.exists())

    def test_rejects_malformed_json(self):
        response = self.client.post(self.endpoint, "{", content_type="application/json", headers=self.headers)
        self.assertEqual(response.status_code, 400)

    def test_rejects_wrong_content_type_and_oversize_payload(self):
        self.assertEqual(self.client.post(self.endpoint, headers=self.headers).status_code, 415)
        self.assertEqual(self.create("a" * 9000).status_code, 413)

    def test_close_is_idempotent_and_filters_work(self):
        pk = self.create().json()["id"]
        close = f"{self.endpoint}{pk}/close/"
        for _ in range(2):
            self.assertEqual(self.client.put(close, headers=self.headers).json(), {"id": pk, "closed": True})
        self.assertEqual(self.client.get(f"{self.endpoint}?status=open", headers=self.headers).json()["tickets"], [])
        closed = self.client.get(f"{self.endpoint}?status=closed", headers=self.headers).json()
        self.assertEqual(closed["counts"], {"total": 1, "open": 0, "closed": 1})
        self.assertEqual(closed["tickets"][0]["id"], pk)

    def test_unknown_ticket_and_status(self):
        self.assertEqual(self.client.put(f"{self.endpoint}999/close/", headers=self.headers).status_code, 404)
        self.assertEqual(self.client.get(f"{self.endpoint}?status=typo", headers=self.headers).status_code, 400)
