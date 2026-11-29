# Raza's Event Finder — CS 416 Progress Report

This extends Homework 4's Ticketmaster event search using Django.

## Requirements completed
- Requirement 2: Bootstrap event cards using the HW4 style.
- Requirement 4: Ticketmaster API requests using Python `requests` in `events/views.py`, rendered using a Django template.
- Requirement 5: SQLite database model `SavedEvent` in `events/models.py`. The Save Event button demonstrates that it persists between searches and restarts.

## Setup (Windows / Replit terminal)
1. Install Python dependencies: `python -m pip install -r requirements.txt`
2. Set the environment variable `TICKETMASTER_API_KEY` to your Ticketmaster Consumer Key. In Replit, use **Secrets** and name the secret `TICKETMASTER_API_KEY`. Do not paste the key into a code file or submit it in your ZIP.
3. Create the database: `python manage.py migrate`
4. Run: `python manage.py runserver 0.0.0.0:8000`
5. Visit the web preview or `http://127.0.0.1:8000/`.
6. Search Music + Hartford, click Save Event, and notice the Saved Events section stays filled after refreshing.

## Notes
- This is a development project, not a deployed production website. The final project requires deployment, full CRUD, dark mode, and additional reporting.
- If running on your own Windows computer instead of Replit, set the key in PowerShell for that session using `$env:TICKETMASTER_API_KEY = "your-key-here"` (don't include the key in screenshots or submissions).
- Write your progress report in your own words, as the professor requires.
