# Viva Questions & Answers (40 Q&A)

## Django MVT & Architecture
1. **What is MVT in Django?** Model (data/DB), View (business logic), Template (HTML presentation).
2. **How does `urls.py` work?** It maps URL patterns to view functions using `path()`.
3. **Why split the project into 5 apps (`core`, `park`, `visitors`, `accounts`, `dashboard`)?** Separation of concerns and modular maintainability.
4. **What is `context_processors.py` used for?** Injecting `site_settings` into every template automatically.
5. **What is `BASE_DIR` in `settings.py`?** The root project directory resolved using `pathlib.Path`.

## ORM & Migrations
6. **What is the Django ORM?** Object-Relational Mapper that lets us query SQLite using Python instead of raw SQL.
7. **Difference between `makemigrations` and `migrate`?** `makemigrations` creates migration files from model changes; `migrate` applies them to the database.
8. **What does `select_related` do?** Performs a SQL JOIN to fetch related ForeignKey objects in one query.
9. **What is `get_or_create`?** Fetches an existing row or creates it if missing, preventing duplicates.
10. **Why add `Meta.indexes`?** Speeds up filtering on frequently queried fields like `booking_code` and `visit_date`.

## Auth, Groups & Permissions
11. **How are roles implemented?** Using Django `Group` objects: `Admin`, `Staff`, and `Visitor`.
12. **How is Staff blocked from Admin pages?** `@admin_required` checks `is_superuser` or `Admin` group membership and raises `PermissionDenied` (403).
13. **How is Visitor blocked from Staff pages?** `@staff_required` checks `Admin` or `Staff` group membership.
14. **How are passwords stored?** Hashed with PBKDF2-SHA256 by Django's auth system, never plaintext.
15. **What does `@login_required` do?** Redirects unauthenticated users to `LOGIN_URL`.

## Security & CSRF
16. **What is CSRF and how is it prevented?** Cross-Site Request Forgery; prevented by `CsrfViewMiddleware` and `{% csrf_token %}` in every POST form.
17. **What is the honeypot field?** A hidden `website` input; bots that fill it are rejected by `HoneypotMixin`.
18. **Why is `DEBUG=False` required in production?** Prevents leaking stack traces and settings; enables `SECURE_SSL_REDIRECT` and secure cookies.
19. **How are file uploads validated?** `validate_image_file` checks `.jpg/.jpeg/.png/.webp` extensions and a 5 MB max size.
20. **Why no raw SQL?** Using Django ORM prevents SQL injection automatically.

## SQLite vs MySQL & Static vs Media
21. **Why SQLite for MVP?** Zero-configuration file-based DB (`db.sqlite3`), ideal for local development and demos.
22. **When would you switch to MySQL/PostgreSQL?** For high-concurrency production traffic.
23. **Difference between `STATIC_URL` and `MEDIA_URL`?** `STATIC` is for CSS/JS assets; `MEDIA` is for user-uploaded images.
24. **Why `STATICFILES_DIRS`?** Tells Django where to find project-level static files (`static/`).

## Bootstrap 5 & Frontend
25. **How does Bootstrap 5 grid work?** 12-column responsive layout using `.container`, `.row`, and `.col-md-*`.
26. **How is the image lightbox implemented?** Vanilla JS opens a Bootstrap 5 Modal when clicking `[data-lightbox-src]`.
27. **How does live search work on FAQs?** Vanilla JS filters `[data-search-item]` elements on `input` event.
28. **Why no React?** Project specification required server-rendered Django templates + Bootstrap 5.

## Signals, Management Commands & Project Decisions
29. **How does `AuditLog` work?** `post_save` and `post_delete` signals in `core/signals.py` log model changes.
30. **Why `ready()` in `CoreConfig`?** Ensures signals are imported when Django starts.
31. **What does `seed_demo` do?** Creates demo users, park content, bookings, enquiries, and Pillow placeholder images.
32. **What does `import_content` do?** Imports facilities, attractions, or activities from CSV with `--dry-run` and error reporting.
33. **Why is there NO online payment?** Out of scope for MVP; visit registration issues a free booking code for gate check-in.
34. **How is booking code uniqueness guaranteed?** `uuid.uuid4().hex[:8].upper()` prefixed with `SP-` and `unique=True` on the column.
35. **How are Chart.js charts populated?** Views serialize aggregated QuerySet counts to JSON and pass them to `<canvas>` scripts.
36. **What is `TimeStampedModel`?** An abstract base model providing `created_at` and `updated_at` to all models.
37. **Why use `slug` fields?** Creates clean, SEO-friendly URLs like `/attractions/spero-attraction-1/`.
38. **How are expired notices hidden?** Filtered by `expiry_date__isnull=True` or `expiry_date__gte=today`.
39. **How does CSV export work in Reports?** `HttpResponse(content_type='text/csv')` with `csv.writer`.
40. **What were the template-label exclusions?** E-commerce/tailoring/fit-page terms in the brief were excluded and documented in `docs/open-questions.md`.
