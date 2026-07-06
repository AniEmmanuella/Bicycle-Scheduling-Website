# Tazanco Cycles — Personal Scheduling Web Application

**SEN 310 Assignment** — Personal scheduling web application built with Python and Django.
**Business:** Tazanco Cycles (bicycle rental & scheduling service), under Tanzanco Enterprise.

## What This App Does

- Browse a catalog of rental bikes (road, mountain, city, hybrid, kids)
- View detailed specs for each bike
- Create an account and sign in
- **Schedule a personal booking**: pick a bike, date, time slot, duration, pickup location, and add-ons
- Prevents double-booking: the same bike cannot be booked twice for the same date + time slot
- View and cancel your own bookings from a personal "My Bookings" dashboard
- Manage everything (bikes, bookings, locations) from the Django admin panel

## Project Structure

```
tazanco_django/
├── manage.py
├── requirements.txt
├── tazanco_project/        # Project settings, root URLs
├── bikes/                  # Bike catalog app (models, views, admin)
│   └── management/commands/seed_bikes.py   # populates sample data
├── bookings/                # Scheduling app (Booking model, forms, views)
├── accounts/                 # Registration / login / logout
├── templates/                # All HTML templates (base, bikes, bookings, accounts)
└── static/                   # CSS, JS, logo images
```

## Setup Instructions

### 1. Create a virtual environment (recommended)
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run migrations (creates the database tables)
```bash
python manage.py migrate
```

### 4. Seed sample bikes (optional but recommended)
```bash
python manage.py seed_bikes
```

### 5. Create an admin account
```bash
python manage.py createsuperuser
```
Follow the prompts (username, email, password).

### 6. Run the development server
```bash
python manage.py runserver
```

### 7. Open the site
- Main site: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

## Key URLs

| Page | URL |
|---|---|
| Home | `/` |
| Bike catalog | `/catalog/` |
| Bike detail | `/bike/<id>/` |
| Sign in | `/accounts/login/` |
| Register | `/accounts/register/` |
| Book a ride (login required) | `/bookings/new/` |
| My bookings (login required) | `/bookings/my-bookings/` |
| Admin panel | `/admin/` |

## Models (Database Design)

**Bike** (`bikes` app)
- name, bike_type, description, price_per_hour
- frame, gears, brakes, wheel_size, weight, max_load (specs)
- rating, image, is_available

**BikeFeature** (`bikes` app)
- Many-to-one with Bike — short feature tags (e.g. "Carbon Frame")

**PickupLocation** (`bookings` app)
- name, address

**Booking** (`bookings` app) — the core scheduling model
- user (ForeignKey to Django's built-in User — makes bookings personal/per-user)
- bike, location, rental_date, time_slot, duration_hours
- add-on booleans (helmet, lock, basket, lights)
- status (pending / confirmed / completed / cancelled)
- booking_ref (auto-generated unique reference)
- **Unique constraint**: prevents two active bookings for the same bike + date + time slot

## Notes for Grading / Demo

- Scheduling logic lives in `bookings/models.py` (the `Booking` model + `clean()` validation) and `bookings/forms.py` (`BookingForm.clean()`), which both check for double-booking conflicts.
- "Personal" scheduling is enforced via `@login_required` decorators in `bookings/views.py` and by filtering `Booking.objects.filter(user=request.user)` so each user only ever sees their own bookings.
- The Django admin (`/admin/`) lets you manage all bikes and bookings as a business owner would.
