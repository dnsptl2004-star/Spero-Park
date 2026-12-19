# Spero Park Connect – Simple Project Explanation

This guide explains how **Spero Park Connect** works in simple, easy-to-understand terms.

---

## 1. What Does This Project Do?
It is a **Park & Visitor Management System** built with **Django 5.2 (Python)**, **SQLite**, and **Bootstrap 5 (HTML/CSS/JS)**.
- **Visitors** can browse park attractions, activities, facilities, trails, events, notices, FAQs, submit enquiries/feedback, and **register for a visit** (getting a unique `SP-XXXXXXXX` booking code).
- **Staff** can log in to the **Portal** (`/portal/`) to check in visitors at the gate and reply to enquiries.
- **Admins** can do everything Staff can, plus add/edit/delete park content, view reports/CSV exports, change site settings, and view the audit log.

---

## 2. Folder & App Structure (5 Simple Apps)

| Folder | Purpose |
| :--- | :--- |
| `config/` | Main Django settings (`settings.py`) and root URLs (`urls.py`). |
| `core/` | Home page, About page, `SiteSetting`, `AuditLog` (tracks changes), and `seed_demo` command. |
| `park/` | All park content: Facilities, Attractions, Activities, Events, Gallery, Notices, Trails, FAQs, and `import_content` CSV command. |
| `visitors/` | Visitor actions: `VisitBooking` (visit registration), `Enquiry` (contact form), `Feedback` (ratings). |
| `accounts/` | User login, registration, "My Bookings" page, and `setup_roles` command (`Admin`, `Staff`, `Visitor`). |
| `dashboard/` | Custom Staff & Admin Portal (`/portal/`) with Chart.js charts, gate check-in, enquiry inbox, CRUD, and CSV reports. |
| `templates/` | All HTML files (using Bootstrap 5). |
| `static/` | Custom CSS (`static/css/style.css`) and JavaScript (`static/js/main.js`). |
| `docs/` | Project documentation, test cases, viva Q&A, and demo script. |

---

## 3. How a Page Loads (Django MVT Flow)
1. **URL (`urls.py`):** User visits `/attractions/` -> Django matches it to `park.views.attraction_list`.
2. **View (`views.py`):** Fetches published attractions from the database (`Model`).
3. **Template (`templates/park/attraction_list.html`):** Displays the data in a clean Bootstrap 5 card grid.

---

## 4. How Roles Work
- **Visitor:** Can register, log in, view their own bookings (`/accounts/my-bookings/`). Blocked from `/portal/` (gets `403 Forbidden`).
- **Staff:** Can access `/portal/`, check in visitors, and reply to enquiries. Blocked from Admin-only pages like `/portal/settings/` and `/portal/audit/`.
- **Admin:** Full access to `/portal/` and `/admin/`.

---

## 5. How to Run Locally (Windows)
1. Run `setup.bat` once (creates `venv`, installs packages, runs `migrate`, runs `seed_demo`).
2. Run `start.bat` to start the server at `http://127.0.0.1:8000/`.
3. Run tests anytime with: `.\venv\Scripts\python.exe manage.py test`.
