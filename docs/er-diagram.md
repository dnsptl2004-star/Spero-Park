# Spero Park Connect – ER Diagram

```mermaid
erDiagram
    User ||--o{ VisitBooking : "makes"
    User ||--o{ AuditLog : "performs"
    Activity ||--o{ VisitBooking : "interested_in"
    GalleryAlbum ||--o{ GalleryImage : "contains"

    User {
        int id PK
        string username
        string email
        string password
    }
    Facility {
        int id PK
        string name
        string slug
        string category
        boolean is_active
    }
    Attraction {
        int id PK
        string name
        string slug
        string category
        boolean is_published
    }
    Activity {
        int id PK
        string name
        string slug
        string timing
        string age_limit
        string fee_info
        boolean is_published
    }
    Event {
        int id PK
        string title
        string slug
        datetime event_date
        string venue
        boolean is_published
    }
    Notice {
        int id PK
        string title
        string notice_type
        date expiry_date
        boolean is_active
    }
    VisitBooking {
        int id PK
        string booking_code UK
        string visitor_name
        string visitor_email
        date visit_date
        int group_size
        boolean checked_in
        datetime checked_in_at
    }
    Enquiry {
        int id PK
        string name
        string email
        string subject
        string status
        text admin_reply
    }
    Feedback {
        int id PK
        string visitor_name
        int rating
        text comment
        boolean is_published
    }
    AuditLog {
        int id PK
        string action
        string model_name
        string object_repr
        datetime created_at
    }
```
