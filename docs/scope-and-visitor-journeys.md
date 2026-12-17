# Scope and Visitor Journeys

## 1. MVP Scope (Assumed Modules M01–M20)
*Status: Assumed, pending client approval.*

- **Public Website (M01–M15):**
  - M01 Home & Landing Page (hero, highlights, quick links, active notices)
  - M02 About the Park (history, mission, timings, contact, directions)
  - M03 Facilities (restrooms, parking, food court, first aid)
  - M04 Attractions (gardens, lakes, trails, viewpoints with categories & images)
  - M05 Activities (boating, cycling, nature walks with timing, age limit, fee info)
  - M06 Visitor Services (guided tours, lost & found, accessibility, park rules)
  - M07 Events (upcoming events with date, venue, description)
  - M08 Gallery (photo albums)
  - M09 Visitor Enquiries (contact form with spam protection, status tracking)
  - M10 Visitor Feedback & Ratings
  - M11 Visit Registration (date, group size, activity interest, unique booking code; **NO online payment**)
  - M13 Notices & Alerts (weather closure, maintenance with expiry date)
  - M14 Park Map & Trails (trail length, difficulty, map image)
  - M15 FAQ
- **Staff & Admin Portal (M12, M16–M20):**
  - M12 Entry Check-in (mark booking checked-in, today's visitor counter)
  - M16 Admin Dashboard (counts, Chart.js charts for visitors & enquiries)
  - M17 Users & Roles (Admin, Staff, Visitor via Django Groups)
  - M18 Reports (visitors/day, enquiries by status, activity popularity, CSV export)
  - M19 Content & Data Import (`import_content` management command from CSV)
  - M20 Site Settings & Audit Log (park name, timings, contact, signal-based audit trail)

## 2. Visitor Groups
1. **Families:** Looking for picnic spots, restrooms, parking, safe activities, and easy visit registration.
2. **Tourists:** Seeking top attractions, viewpoints, park timings, directions, and guided tours.
3. **School Groups:** Planning group visits, checking accessibility, rules, educational trails, and group booking codes.
4. **Nature Lovers:** Interested in trails, difficulty levels, birdwatching/nature walks, and seasonal notices.

## 3. Administrator & Staff Responsibilities
- **Staff:** Reply to visitor enquiries, update enquiry status, perform gate entry check-in using booking codes, view dashboard metrics.
- **Admin:** All Staff permissions plus full CRUD on park content (facilities, attractions, activities, events, notices, FAQs), manage site settings, view audit logs, export reports, and run/review data imports.

## 4. Visitor Journeys
1. **Plan & Register a Visit:** Home (M01) -> Check Notices (M13) -> Browse Attractions/Activities (M04/M05) -> Submit Visit Registration (M11) -> Receive Unique Booking Code -> Present Code at Gate (M12).
2. **Submit an Enquiry:** About/Contact (M02/M09) -> Fill Enquiry Form -> Staff Replies in Portal -> Status Updated to Closed.
3. **Share Feedback:** Visit Park -> Submit Feedback & Rating (M10) -> Published on Park Page.

```mermaid
flowchart LR
    A[Home M01] --> B{Check Notices M13}
    B --> C[Browse Attractions M04 & Activities M05]
    C --> D[Visit Registration M11]
    D --> E[Receive Unique Booking Code]
    E --> F[Gate Entry Check-in M12]
    A --> G[Submit Enquiry M09]
    G --> H[Staff Reply & Close]
    F --> I[Submit Feedback M10]
```

## 5. Acceptance Criteria
- All public pages (M01–M15) load with HTTP 200 and responsive Bootstrap 5 layout.
- Visit registration generates a unique booking code without any online payment step.
- Staff can check in visitors and reply to enquiries; Staff cannot access Admin-only settings or audit logs.
- Visitors can register, log in, and view "My Bookings".
- Automated test suite passes with zero errors.

## 6. Out-of-Scope List
- Online payment gateway / ticket purchasing.
- E-commerce, shopping cart, tailoring, or fit-page features (erroneous template labels).
- Native mobile apps (iOS/Android).
- Real-time GPS tracking on trails.
