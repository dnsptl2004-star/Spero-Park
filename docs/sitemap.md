# Spero Park Connect – Sitemap

```mermaid
flowchart TD
    Home["/ Home (M01)"] --> About["/about/ About Park (M02)"]
    Home --> Facilities["/facilities/ Facilities (M03)"]
    Home --> Attractions["/attractions/ Attractions (M04)"]
    Attractions --> AttractionDetail["/attractions/<slug>/ Detail"]
    Home --> Activities["/activities/ Activities (M05)"]
    Activities --> ActivityDetail["/activities/<slug>/ Detail"]
    Home --> Services["/services/ Visitor Services (M06)"]
    Home --> Events["/events/ Events (M07)"]
    Events --> EventDetail["/events/<slug>/ Detail"]
    Home --> Gallery["/gallery/ Gallery (M08)"]
    Home --> Trails["/trails/ Park Map & Trails (M14)"]
    Home --> Notices["/notices/ Notices & Alerts (M13)"]
    Home --> FAQ["/faq/ FAQ (M15)"]
    Home --> Enquiry["/enquiry/ Contact & Enquiry (M09)"]
    Home --> Feedback["/feedback/ Visitor Feedback (M10)"]
    Home --> Book["/book/ Visit Registration (M11)"]
    Home --> Accounts["/accounts/ Login, Register, My Bookings (M17)"]
    Home --> Portal["/portal/ Staff & Admin Portal (M12, M16-M20)"]
    Portal --> Dashboard["/portal/ Dashboard (M16)"]
    Portal --> CheckIn["/portal/bookings/ Check-in (M12)"]
    Portal --> Enquiries["/portal/enquiries/ Enquiry Inbox (M09)"]
    Portal --> Reports["/portal/reports/ Reports & CSV (M18)"]
    Portal --> Settings["/portal/settings/ Site Settings (M20)"]
    Portal --> Audit["/portal/audit/ Audit Log (M20)"]
```
