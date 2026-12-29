from django.db import models
from django.contrib.auth.models import User

class Bus(models.Model):
    BUS_TYPES = [('AC', 'AC'), ('NON_AC', 'Non-AC'), ('SLEEPER', 'Sleeper'), ('SEATER', 'Seater')]
    bus_number = models.CharField(max_length=20, unique=True)
    bus_name = models.CharField(max_length=100)
    bus_type = models.CharField(max_length=20, choices=BUS_TYPES)
    total_seats = models.PositiveIntegerField(default=40)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.bus_name} - {self.bus_number}"

class Route(models.Model):
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    distance = models.DecimalField(max_digits=8, decimal_places=2)
    duration = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.source} → {self.destination}"

class Schedule(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='schedules')
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='schedules')
    travel_date = models.DateField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    fare = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.bus} | {self.route} | {self.travel_date}"

class Seat(models.Model):
    SEAT_TYPES = [('WINDOW', 'Window'), ('NORMAL', 'Normal')]
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, related_name='seats')
    seat_number = models.CharField(max_length=10)
    seat_type = models.CharField(max_length=20, choices=SEAT_TYPES, default='NORMAL')

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['bus', 'seat_number'], name='unique_bus_seat')
        ]

    def __str__(self):
        return f"{self.bus.bus_number} - Seat {self.seat_number}"

class Booking(models.Model):
    STATUS_CHOICES = [('PENDING', 'Pending'), ('CONFIRMED', 'Confirmed'), ('CANCELLED', 'Cancelled')]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE, related_name='bookings')
    seats = models.ManyToManyField(Seat, related_name='bookings')
    booking_date = models.DateTimeField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')

    def __str__(self):
        return f"Booking #{self.id} - {self.user.username}"

class Passenger(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='passengers')
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE, related_name='passengers')
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=20)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['booking', 'seat'], name='unique_passenger_booking_seat')
        ]

    def __str__(self):
        return f"{self.name} - Seat {self.seat.seat_number}"

class Payment(models.Model):
    PAYMENT_METHODS = [('CASH', 'Cash'), ('UPI', 'UPI'), ('CARD', 'Card'), ('NET_BANKING', 'Net Banking')]
    PAYMENT_STATUS = [('PENDING', 'Pending'), ('SUCCESS', 'Success'), ('FAILED', 'Failed')]
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    transaction_id = models.CharField(max_length=100, unique=True)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default='PENDING')
    payment_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.booking} - {self.payment_status}"

class Cancellation(models.Model):
    CANCELLATION_STATUS = [('REQUESTED', 'Requested'), ('APPROVED', 'Approved'), ('REFUNDED', 'Refunded')]
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='cancellation')
    reason = models.TextField()
    cancelled_at = models.DateTimeField(auto_now_add=True)
    refund_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=CANCELLATION_STATUS, default='REQUESTED')

    def __str__(self):
        return f"Cancellation - {self.booking}"