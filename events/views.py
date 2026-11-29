import os

import requests
from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import SavedEvent


# Looks up Ticketmaster events using the Python requests package.
def home(request):
    category = request.GET.get("category", "").strip()
    city = request.GET.get("city", "").strip()
    events = []
    error = ""

    if category and city:
        api_key = os.environ.get("TICKETMASTER_API_KEY", "").strip()
        if not api_key:
            error = "Ticketmaster API key is missing. Add TICKETMASTER_API_KEY to your environment."
        else:
            try:
                response = requests.get(
                    "https://app.ticketmaster.com/discovery/v2/events.json",
                    params={"apikey": api_key, "classificationName": category, "city": city, "sort": "date,asc"},
                    timeout=15,
                )
                response.raise_for_status()
                data = response.json()
                for event in data.get("_embedded", {}).get("events", []):
                    venue = (event.get("_embedded", {}).get("venues") or [{}])[0]
                    dates = event.get("dates", {}).get("start", {})
                    images = event.get("images") or []
                    image = max(images, key=lambda item: item.get("width", 0)).get("url", "") if images else ""
                    events.append({
                        "id": event.get("id", ""),
                        "name": event.get("name", "Unknown event"),
                        "image": image,
                        "date": dates.get("localDate", ""),
                        "time": dates.get("localTime", ""),
                        "venue": venue.get("name", ""),
                        "city": venue.get("city", {}).get("name", city),
                        "state": venue.get("state", {}).get("stateCode", ""),
                        "address": venue.get("address", {}).get("line1", ""),
                        "url": event.get("url", ""),
                    })
            except (requests.RequestException, ValueError):
                error = "Could not load Ticketmaster events. Check your API key and try again."

    return render(request, "events/home.html", {
        "events": events,
        "category": category,
        "city": city,
        "error": error,
        "saved_events": SavedEvent.objects.order_by("name"),
        "searched": bool(category and city),
    })


# Stores a selected Ticketmaster event in the database.
@require_POST
def save_event(request):
    event_id = request.POST.get("event_id", "").strip()
    event_name = request.POST.get("event_name", "").strip()
    if event_id and event_name:
        _, created = SavedEvent.objects.get_or_create(
            ticketmaster_id=event_id[:100],
            defaults={
                "name": event_name[:250],
                "date": request.POST.get("event_date", "")[:40],
                "venue": request.POST.get("event_venue", "")[:200],
                "city": request.POST.get("event_city", "")[:100],
                "ticket_url": request.POST.get("event_url", "")[:500],
            },
        )
        messages.success(request, "Event saved!" if created else "This event is already saved.")
    return redirect("home")
