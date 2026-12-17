# Content and Data Audit

> [!IMPORTANT]
> **Platform Export Note:** The existing platform API or data export format is **NOT specified** in the client brief and must be confirmed with the client before production migration.

## 1. Current Website Inventory Template

| Current Page / URL | Content Type | Proposed Module | Action (Reuse / Update / Remove) | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `/` (Home) | Hero, highlights | M01 Home | Update | Refresh with Bootstrap 5 layout |
| `/about` | Park history, timings | M02 About | Reuse | Verify current timings with client |
| `/facilities` | Restrooms, parking | M03 Facilities | Update | Standardize icons and descriptions |
| `/attractions` | Gardens, lakes | M04 Attractions | Update | Add categories and high-res images |
| `/activities` | Boating, cycling | M05 Activities | Update | Add age limits and fee info |
| `/events` | Upcoming events | M07 Events | Reuse | Archive past events |
| `/contact` | Contact form | M09 Enquiries | Update | Add status tracking in portal |
| `/catalogue`, `/fit-guide` | Template labels | N/A | **Remove** | Not applicable to a park system |

## 2. Missing / Outdated Info Checklist
- [ ] Confirm official park opening and closing hours.
- [ ] Confirm exact entry/activity fee text (informational only, no online payment).
- [ ] Obtain official high-resolution park map image for M14.
- [ ] Obtain official park photos for Gallery (M08) and Attractions (M04).
- [ ] Confirm emergency contact numbers for First Aid / Lost & Found (M06).

## 3. Source Data Formats
- **Expected:** CSV files (UTF-8) for bulk import via `python manage.py import_content`.
- **Unconfirmed:** Legacy CMS database dump or REST API endpoints (awaiting client confirmation).
