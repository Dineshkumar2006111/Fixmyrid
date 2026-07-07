# FixMyRide 🔧🚗

**FixMyRide** is a Django-based on-demand mechanic booking platform. Customers with a broken-down
bike or car can find verified, nearby mechanics, book them instantly, and track the job from
request to completion.

## Features

- **Customer**: register/login, add vehicles, find nearby mechanics (by location + radius), book a
  mechanic, track booking status live, view booking history, rate & review, raise complaints.
- **Mechanic**: register/login (with document upload for verification), toggle Online/Offline
  availability, accept/reject requests, update job status (On The Way → Repairing → Completed),
  view completed jobs & reviews, manage profile.
- **Admin**: verify mechanics, manage customers, view all bookings, handle complaints, manage
  services/problem categories, view reports — via a custom admin panel at `/admin-panel/` (plus the
  standard Django admin at `/django-admin/`).
- Bootstrap 5 UI (via CDN) with a custom FixMyRide theme, responsive layouts, dashboards, status
  trackers, and star ratings.
- Email notifications (booking requested / accepted / completed) using Django's console email
  backend for easy local development.

## Project Structure

```
fixmyrid/
│
├── fixmyrid/          # Project settings, root urls, wsgi/asgi
├── core/              # Public pages (home, about, services, contact, faqs)
├── accounts/          # Custom User model, auth, registration, admin panel views
├── customer/          # Vehicles, dashboard, find-mechanic flow
├── mechanic/          # Mechanic profile, dashboard, availability, jobs
├── bookings/          # ServiceRequest model & booking flow
├── services/          # Service & ProblemCategory models + seed_data command
├── reviews/           # Ratings & reviews
├── complaints/        # Customer complaints
├── notifications/      # Email notification helper
├── api/               # Lightweight JSON endpoint (nearby mechanics)
├── templates/         # All HTML templates (Bootstrap 5)
├── static/            # CSS/JS
├── media/             # Uploaded documents & profile photos
└── manage.py
```

## Getting Started

1. **Create a virtual environment & install dependencies**

   ```bash
   python -m venv venv
   source venv/bin/activate   # venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

2. **Run migrations**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Seed default services & problem categories**

   ```bash
   python manage.py seed_data
   ```

4. **Create an admin (superuser) account**

   ```bash
   python manage.py createsuperuser
   ```

   Log in with this account at `/accounts/login/` — you'll be redirected to the custom Admin
   Dashboard at `/admin-panel/`. You can also manage raw data at `/django-admin/`.

5. **Run the development server**

   ```bash
   python manage.py runserver
   ```

   Visit `http://127.0.0.1:8000/`.

## Notes

- New mechanics are unverified by default; approve them from **Admin Panel → Mechanic Approval**
  (or the Django Admin) so they appear in customer search results.
- Mechanics should set their **latitude/longitude** on their profile page for distance-based
  search to work; customers can share their live location via the browser's geolocation API on
  the "Find Mechanic" page.
- Emails are printed to the console (development-only `EMAIL_BACKEND`). Swap this out for a real
  SMTP backend in `fixmyrid/settings.py` for production use.
