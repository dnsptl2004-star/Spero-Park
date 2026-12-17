# Scope Migration Map

*Note: All modules M01–M20 are **assumed, pending client approval**.*

## 1. Source Content to Target Model Mapping

| Source Content | Module | Target App & Model | Target Fields | Needs Client Cleanup? |
| :--- | :--- | :--- | :--- | :--- |
| Home banners & highlights | M01 | `park.Notice`, `core.SiteSetting` | `title`, `message`, `park_name` | Yes (confirm copy) |
| About & timings | M02 | `core.SiteSetting` | `about_text`, `timings`, `address`, `phone`, `email` | Yes (verify hours) |
| Facilities list | M03 | `park.Facility` | `name`, `slug`, `category`, `description`, `location_note`, `is_active` | Yes (standardize categories) |
| Attractions | M04 | `park.Attraction` | `name`, `slug`, `category`, `description`, `image`, `is_published` | Yes (images needed) |
| Activities | M05 | `park.Activity` | `name`, `slug`, `timing`, `age_limit`, `fee_info`, `description` | Yes (confirm fees) |
| Visitor services | M06 | `park.VisitorService` | `title`, `service_type`, `description`, `contact_info` | No |
| Events | M07 | `park.Event` | `title`, `slug`, `event_date`, `venue`, `description`, `image` | Yes (archive old) |
| Photo albums | M08 | `park.GalleryAlbum`, `GalleryImage` | `title`, `description`, `image`, `caption` | Yes (real photos) |
| Contact submissions | M09 | `visitors.Enquiry` | `name`, `email`, `subject`, `message`, `status`, `admin_reply` | No |
| Visitor reviews | M10 | `visitors.Feedback` | `visitor_name`, `rating`, `comment`, `is_published` | No |
| Visit bookings | M11/M12 | `visitors.VisitBooking` | `booking_code`, `visit_date`, `group_size`, `activity_interest`, `checked_in` | No |
| Alerts | M13 | `park.Notice` | `title`, `notice_type`, `message`, `expiry_date`, `is_active` | No |
| Trails & map | M14 | `park.Trail` | `name`, `length_km`, `difficulty`, `description`, `map_image` | Yes (map image) |
| FAQs | M15 | `park.FAQ` | `question`, `answer`, `order`, `is_published` | No |

## 2. Dependencies & Unresolved Decisions
- **Dependencies:** Client must provide official park images, trail map, and legacy data export format.
- **Unresolved Decisions:** Confirmation of M01–M20 scope and removal of e-commerce/tailoring template labels.

## 3. Sign-Off Section
- **Client Representative:** ______________________ Date: __________
- **Project Lead:** ______________________ Date: __________
