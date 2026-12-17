# Spero Park Connect – Project Progress

**Project:** Spero Park Connect – Park and Visitor Management System  
**Workspace:** `c:\Users\dnspt\OneDrive\Desktop\Spero Park` (`D:\SperoParkConnect` was not writable in sandbox)  
**Duration:** 01/12/2026 to 15/04/2027 (Week 1 Discovery + Working MVP)

## Phases Checklist

- [x] **Phase 1: Discovery Documents (`docs/`)** — Done: created 6 discovery docs (scope, audit, migration map, open questions, sitemap, ER diagram)
- [x] **Phase 2: Django Project Setup** — Done: venv, Django 5.2, 5 apps, .env, .gitignore, settings.py
- [x] **Phase 3: Models and Admin** — Done: core, park, visitors models, admin registration, setup_roles, AuditLog signals
- [x] **Phase 4: Public Website (Bootstrap 5)** — Done: base template, M01-M15 public pages, forms with honeypot, accounts, 404/500
- [x] **Phase 5: Staff and Admin Portal** — Done: dashboard with Chart.js, enquiry inbox, gate check-in, CRUD, reports/CSV, settings, audit log
- [x] **Phase 6: Data Import (`import_content`)** — Done: management command with dry-run & error report, sample CSVs, migration-howto.md
- [x] **Phase 7: Seed Data (`seed_demo`)** — Done: 1 admin, 2 staff, 3 visitors, 8 facilities, 8 attractions, 6 activities, 5 events, 5 notices, 10 FAQs, 15 enquiries, 20 bookings, feedback, Pillow images
- [x] **Phase 8: Testing and Security** — Done: 8/8 Django tests passing; CSRF, honeypot, role permissions, image validation, and deploy checks verified
- [x] **Phase 9: Final Delivery** — Done: setup.bat, start.bat, README.md, test-cases.md, viva-qa.md (40 Q&A), demo-script.md

## Known Issues
- `D:\SperoParkConnect` is outside the active sandbox workspace; project is built in `c:\Users\dnspt\OneDrive\Desktop\Spero Park`.
