# Test Cases and Actual Results

**Test Run Command:** `.\venv\Scripts\python.exe manage.py test`  
**Result:** `Ran 8 tests in 13.919s — OK` (0 failures, 0 errors, 0 skipped)

| ID | Test Case | Module | Expected | Actual Result |
| :--- | :--- | :--- | :--- | :--- |
| TC01 | `test_public_pages_return_200` | M01–M15 | All 16 public URLs return HTTP 200 | **PASS** |
| TC02 | `test_booking_code_uniqueness_and_valid_form` | M11 | Valid booking redirects (302) and generates unique `SP-` code | **PASS** |
| TC03 | `test_invalid_past_booking_date_and_honeypot` | M09, M11 | Past visit date & honeypot spam submissions rejected | **PASS** |
| TC04 | `test_csv_import_command` | M19 | `--dry-run` does not save; normal run imports CSV rows | **PASS** |
| TC05 | `test_visitor_blocked_from_staff_portal` | M17 | Visitor receives HTTP 403 on `/portal/` | **PASS** |
| TC06 | `test_staff_allowed_portal_but_blocked_from_admin_pages` | M17 | Staff gets 200 on `/portal/`, 403 on `/portal/settings/` & `/portal/audit/` | **PASS** |
| TC07 | `test_staff_checkin_flow` | M12 | Staff POST marks `VisitBooking.checked_in = True` | **PASS** |
| TC08 | `test_admin_reports_and_csv_export` | M18 | Admin gets 200 on reports and valid `text/csv` download | **PASS** |
