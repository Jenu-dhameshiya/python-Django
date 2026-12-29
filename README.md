# Bus Reservation System - Django

The home page now has **three completely separate functions**:

1. **Search Buses** - `/search/` - searches buses by source and destination only.
2. **Book Seat** - `/book-seat/` - separate booking page where the user selects a bus and then enters passenger/seat details.
3. **Manage Booking** - `/manage/` - logged-in users view and cancel their own bookings.

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

If you previously received `no such table: booking_bus` and this is a fresh college project with no important data, delete `db.sqlite3` and run `python manage.py migrate` again.
