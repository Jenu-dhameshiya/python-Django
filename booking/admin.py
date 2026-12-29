from django.contrib import admin
from .models import Bus, Route, Schedule, Seat, Booking, Passenger, Payment, Cancellation

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('bus_number', 'bus_name', 'bus_type', 'total_seats', 'is_active')
    list_filter = ('bus_type', 'is_active')
    search_fields = ('bus_number', 'bus_name')

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        existing_seats = obj.seats.count()
        if existing_seats < obj.total_seats:
            for i in range(existing_seats + 1, obj.total_seats + 1):
                Seat.objects.create(bus=obj, seat_number=str(i), seat_type='NORMAL')
        elif existing_seats > obj.total_seats:
            extra_seats = obj.seats.order_by('-id')[:existing_seats - obj.total_seats]
            for seat in extra_seats:
                seat.delete()

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('source', 'destination', 'distance', 'duration')
    search_fields = ('source', 'destination')

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('bus', 'route', 'travel_date', 'departure_time', 'arrival_time', 'fare')
    list_filter = ('travel_date', 'bus', 'route')
    search_fields = ('bus__bus_number', 'bus__bus_name', 'route__source', 'route__destination')

@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display = ('bus', 'seat_number', 'seat_type')
    list_filter = ('seat_type', 'bus')
    search_fields = ('seat_number', 'bus__bus_number')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'schedule', 'total_amount', 'status', 'booking_date')
    list_filter = ('status', 'booking_date')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('booking_date',)

@admin.register(Passenger)
class PassengerAdmin(admin.ModelAdmin):
    list_display = ('booking', 'seat', 'name', 'age', 'gender')
    list_filter = ('gender',)
    search_fields = ('name', 'booking__id', 'seat__seat_number')

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'booking', 'amount', 'payment_method', 'transaction_id', 'payment_status', 'payment_date')
    list_filter = ('payment_method', 'payment_status', 'payment_date')
    search_fields = ('transaction_id', 'booking__passenger_name')
    readonly_fields = ('payment_date',)

@admin.register(Cancellation)
class CancellationAdmin(admin.ModelAdmin):
    list_display = ('id', 'booking', 'reason', 'refund_amount', 'status', 'cancelled_at')
    list_filter = ('status', 'cancelled_at')
    search_fields = ('booking__passenger_name', 'reason')
    readonly_fields = ('cancelled_at',)