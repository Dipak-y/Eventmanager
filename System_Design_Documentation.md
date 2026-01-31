# Event Management System - System Design Documentation

## 1. Overview
The Event Management System is a web-based platform designed to facilitate the creation, management, and booking of events. It provides a seamless interface for users to discover events and for administrators to manage attendees and logistics.

## 2. Architecture
The system follows the Model-View-Template (MVT) architecture pattern provided by Django.

### Components:
- **Frontend**: HTML5, CSS3, Bootstrap 5, Leaflet.js (OpenStreetMap).
- **Backend**: Django 5.x (Python 3.11).
- **Database**: SQLite.
- **Documentation**: Doxygen, Mermaid.js.

## 3. Features
- User Authentication (Login/Signup).
- Event Listing with real-time filtering.
- Interactive Map for event locations.
- Booking System with capacity enforcement.
- Admin Dashboard for event and user management.

## 4. Technical Diagrams
- **ER Diagram**: Defines relationships between Users, Events, and Bookings.
- **DFD**: Illustrates the flow of data through the registration and booking processes.
- **Activity Diagram**: Outlines the user journey from landing to successful booking.
