# Event Management System

## Overview
This is a Django-based Event Management System that allows users to view and book events. Administrators can manage events, bookings, and users through the Django admin panel.

## Project Structure
```
event_management/         # Django project root
├── manage.py            # Django management script
├── db.sqlite3           # SQLite database
├── event_management/    # Django settings module
│   ├── settings.py      # Project settings
│   ├── urls.py          # URL routing
│   └── wsgi.py          # WSGI application
├── eventapp/            # Event management app
├── userapp/             # User management app
├── template/            # HTML templates
└── static/              # Static files
```

## Tech Stack
- Python 3.11
- Django 5.x
- SQLite database
- Gunicorn (production server)

## Running the Application
The application runs on port 5000 using the Django development server.

Development: `python manage.py runserver 0.0.0.0:5000`
Production: Uses Gunicorn via deployment configuration

## Features
- User registration and authentication
- Event listing and viewing
- Event booking system
- Admin panel for managing events, bookings, and users

## Recent Changes
- 2026-01-29: UI/UX Enhancement & System Improvements
  - Upgraded frontend to Bootstrap 5 for a modern, responsive look.
  - Redesigned all templates (Home, Events, Booking, Login, Registration) for better usability.
  - Implemented Django messages framework for real-time user feedback (success/error/info).
  - Refined forms with custom Bootstrap widgets and labels.
  - Improved view logic for better redirection and authentication handling.
  - Fixed line-ending issues (CRLF to LF) across the codebase.
  - Integrated OpenStreetMap (OSM) for all event locations, providing a free and open-source mapping alternative.
