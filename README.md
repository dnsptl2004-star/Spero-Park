# Spero Park Connect – Park and Visitor Management System

A simple, beginner-friendly Django + Bootstrap 5 web application for managing park information, facilities, attractions, activities, and visitor enquiries.

## Apps Structure (3 Apps)
- `park/` — `ParkInfo`, `Facility`, `Attraction`, `Activity` & public pages
- `visitors/` — `Enquiry` & public contact form
- `accounts/` — Admin login/logout, dashboard, CRUD, and enquiry management

## How to Run Locally
```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py seed_sample
python manage.py runserver
```
Open `http://127.0.0.1:8000/` in your browser.

**Demo Admin Login:** `admin` / `admin123` (at `/accounts/login/` or `/admin/`)
