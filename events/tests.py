import os
from unittest.mock import Mock, patch

from django.test import TestCase

from .models import SavedEvent


class EventFinderTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Raza's Event Finder")

    @patch("events.views.requests.get")
    def test_ticketmaster_results_use_django_template(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "_embedded": {"events": [{
                "id": "test-123",
                "name": "Sample Concert",
                "dates": {"start": {"localDate": "2026-12-01"}},
                "_embedded": {"venues": [{"name": "Test Arena", "city": {"name": "Hartford"}}]},
            }]}
        }
        mock_get.return_value = mock_response
        with patch.dict(os.environ, {"TICKETMASTER_API_KEY": "test-only-key"}):
            response = self.client.get("/", {"category": "Music", "city": "Hartford"})
        self.assertContains(response, "Sample Concert")
        self.assertContains(response, "Test Arena")
        mock_get.assert_called_once()

    def test_saved_event_is_persistent(self):
        response = self.client.post("/save/", {
            "event_id": "test-123", "event_name": "Sample Concert", "event_city": "Hartford"
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(SavedEvent.objects.count(), 1)
        self.assertContains(self.client.get("/"), "Sample Concert")
