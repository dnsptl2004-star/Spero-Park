# Spero Park Connect – Park and Visitor Management System

A Django 5.2 LTS + Bootstrap 5 web application for managing park information, attractions, activities, visitor bookings, gate check-in, enquiries, feedback, and reporting.

## Quick Setup (Windows)
1. Double-click `setup.bat` (or run `setup.bat` in terminal) to create `venv`, install dependencies, run migrations, and seed demo data.
2. Double-click `start.bat` (or run `start.bat`) to start the development server at `http://127.0.0.1:8000/`.

## Demo Credentials
| Role | Username | Password |
| :--- | :--- | :--- |
| Admin | `admin_demo` | `Demo@12345` |
| Staff | `staff1_demo` / `staff2_demo` | `Demo@12345` |
| Visitor | `visitor1_demo` / `visitor2_demo` / `visitor3_demo` | `Demo@12345` |

## Key URLs
- `/` — Home (M01)
- `/about/` — About the Park (M02)
- `/facilities/`, `/attractions/`, `/activities/`, `/services/`, `/events/`, `/gallery/`, `/trails/`, `/notices/`, `/faq/` — Public Park Pages (M03–M15)
- `/enquiry/`, `/feedback/`, `/book/` — Visitor Forms (M09–M11)
- `/accounts/login/`, `/accounts/register/`, `/accounts/my-bookings/` — Visitor Accounts (M17)
- `/portal/` — Staff & Admin Portal (M12, M16, M18, M20)
- `/admin/` — Django Admin

## Project Structure
- `config/` — Django settings and root URLs
- `core/` — SiteSetting, AuditLog, signals, `seed_demo` command
- `park/` — Park content models, views, and `import_content` CSV command
- `visitors/` — Enquiry, Feedback, VisitBooking models and public forms
- `accounts/` — Registration, login, My Bookings, `setup_roles` command
- `dashboard/` — Staff & Admin Portal, Chart.js dashboard, CRUD, reports
- `docs/` — Discovery documents, test cases, viva Q&A, demo script
