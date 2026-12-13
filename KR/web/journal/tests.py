from unittest.mock import patch

from django.test import Client, SimpleTestCase

from .client import APIError


class JournalWeb(SimpleTestCase):
    @patch("journal.views.request_api", side_effect=APIError(503))
    def test_service_unavailable(self, request_api):
        response = self.client.get("/")
        self.assertContains(response, "Сервис заявок временно недоступен", status_code=503)
        self.assertEqual(self.client.get("/health/").status_code, 503)

    def test_csrf_required_for_write(self):
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.post("/", {"title": "Сеть", "author": "Иван"}).status_code, 403)

    @patch("journal.views.request_api", return_value={"id": 9})
    def test_create_uses_json_service(self, request_api):
        response = self.client.post("/", {"title": "Сеть", "author": "Иван"})
        self.assertRedirects(response, "/", fetch_redirect_response=False)
        request_api.assert_called_once_with("/api/v1/tickets/", "POST", {"title": "Сеть", "author": "Иван"})
