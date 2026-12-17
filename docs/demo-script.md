# 10-Minute Demo Script – Spero Park Connect

1. **Minute 0–2 | Public Website (M01–M08, M13–M15):**
   - Open `http://127.0.0.1:8000/`. Show hero banner, active notices, featured attractions, activities, and events.
   - Click **Attractions** -> filter by category -> open detail page.
   - Click **Gallery** -> click an image to show the Bootstrap lightbox modal.
   - Click **FAQ** -> type in live search box.
2. **Minute 2–4 | Visit Registration (M11) & Enquiry (M09):**
   - Click **Plan Visit** -> fill form -> submit -> show generated `SP-XXXXXXXX` booking code.
   - Click **Contact** -> submit a visitor enquiry.
3. **Minute 4–6 | Staff Portal & Gate Check-in (M12, M16):**
   - Log in as `staff1_demo` (`Demo@12345`).
   - Open **Portal** -> show Chart.js charts and today's visitor counter.
   - Open **Gate Check-in** -> search booking code -> click **Check In** -> show updated counter.
   - Open **Enquiry Inbox** -> reply to the new enquiry and mark as `Closed`.
4. **Minute 6–8 | Admin Portal, CRUD, Reports & Audit (M17, M18, M20):**
   - Log in as `admin_demo` (`Demo@12345`).
   - Show **Manage Park Content** (add/edit/delete a notice) and **Reports** -> click **Export Bookings CSV**.
   - Open **Audit Log** to show the recorded create/update/delete actions.
5. **Minute 8–10 | CLI & Tests:**
   - Show `python manage.py import_content facilities data/samples/facilities_sample.csv --dry-run`.
   - Show `python manage.py test` passing all 8 tests.
