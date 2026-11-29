from django.db import models


# Saves Ticketmaster events in a local SQLite database.
class SavedEvent(models.Model):
    ticketmaster_id = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=250)
    date = models.CharField(max_length=40, blank=True)
    venue = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=100, blank=True)
    ticket_url = models.URLField(max_length=500, blank=True)

    def __str__(self):
        return self.name
