from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Bus, Route, Schedule, Seat, Booking, Passenger, Payment, Cancellation

def home(request):
    buses = Bus.objects.filter(is_active=True)
    return render(request, 'home.html', {'buses': buses})

def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        if not username or not email or not password or not confirm_password:
            messages.error(request, 'Please fill all fields.')
            return render(request, 'register.html')
        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'register.html')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'register.html')
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return render(request, 'register.html')
        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, 'Registration successful. Please login.')
        return redirect('login')
    return render(request, 'register.html')

def schedule_list(request):
    schedules = Schedule.objects.filter(bus__is_active=True).select_related('bus', 'route')
    return render(request, 'schedule.html', {'schedules': schedules})

def search_result(request):
    source = request.GET.get('source', '')
    destination = request.GET.get('destination', '')
    travel_date = request.GET.get('travel_date', '')
    schedules = Schedule.objects.all()
    if source:
        schedules = schedules.filter(route__source__icontains=source)
    if destination:
        schedules = schedules.filter(route__destination__icontains=destination)
    if travel_date:
        schedules = schedules.filter(travel_date=travel_date)
    schedules = schedules.filter(bus__is_active=True).select_related('bus', 'route')
    return render(request, 'search-result.html', {'schedules': schedules})

@login_required
def book_seat(request, schedule_id):
    schedule = get_object_or_404(Schedule, id=schedule_id)
    seats = Seat.objects.filter(bus=schedule.bus).order_by('id')
    booked_seats = Booking.objects.filter(schedule=schedule, status__in=['PENDING', 'CONFIRMED']).values_list('seats__id', flat=True)
    return render(request, 'book-seat.html', {'schedule': schedule, 'seats': seats, 'booked_seats': booked_seats})

@login_required
def booking_details(request, schedule_id):
    schedule = get_object_or_404(Schedule, id=schedule_id)
    seats_param = request.GET.get('seats', '')
    if not seats_param:
        messages.error(request, 'Please select at least one seat.')
        return redirect('book_seat', schedule_id=schedule.id)
    try:
        seat_ids = [int(seat_id) for seat_id in seats_param.split(',') if seat_id.strip()]
    except ValueError:
        messages.error(request, 'Invalid seat selection.')
        return redirect('book_seat', schedule_id=schedule.id)
    seat_ids = list(dict.fromkeys(seat_ids))
    selected_seats = Seat.objects.filter(id__in=seat_ids, bus=schedule.bus).order_by('id')
    if selected_seats.count() != len(seat_ids):
        messages.error(request, 'One or more selected seats are invalid.')
        return redirect('book_seat', schedule_id=schedule.id)
    booked_seats = Booking.objects.filter(schedule=schedule, status__in=['PENDING', 'CONFIRMED'], seats__id__in=seat_ids).values_list('seats__id', flat=True).distinct()
    booked_seats = list(booked_seats)
    if booked_seats:
        messages.error(request, 'One or more selected seats are already booked.')
        return redirect('book_seat', schedule_id=schedule.id)
    total_amount = schedule.fare * selected_seats.count()

    if request.method == 'POST':
        for seat in selected_seats:
            passenger_name = request.POST.get(f'passenger_name_{seat.id}', '').strip()
            passenger_age = request.POST.get(f'passenger_age_{seat.id}', '').strip()
            passenger_gender = request.POST.get(f'passenger_gender_{seat.id}', '').strip()
            if not passenger_name or not passenger_age or not passenger_gender:
                messages.error(request, f'Please enter passenger details for Seat {seat.seat_number}.')
                return render(request, 'booking-details.html', {'schedule': schedule, 'seats': selected_seats, 'total_amount': total_amount})

        booking = Booking.objects.create(user=request.user, schedule=schedule, total_amount=total_amount, status='PENDING')
        booking.seats.set(selected_seats)

        for seat in selected_seats:
            Passenger.objects.create(booking=booking, seat=seat, name=request.POST.get(f'passenger_name_{seat.id}').strip(), age=int(request.POST.get(f'passenger_age_{seat.id}')), gender=request.POST.get(f'passenger_gender_{seat.id}').strip())

        return redirect('payment', booking_id=booking.id)

    return render(request, 'booking-details.html', {'schedule': schedule, 'seats': selected_seats, 'total_amount': total_amount})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related('schedule', 'schedule__bus', 'schedule__route').prefetch_related('seats', 'passengers', 'payment', 'cancellation').order_by('-booking_date')
    return render(request, 'my-bookings.html', {'bookings': bookings})

@login_required
def payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    existing_payment = Payment.objects.filter(booking=booking).first()
    if existing_payment:
        return render(request, 'payment-success.html', {'booking': booking, 'payment_method': existing_payment.payment_method, 'transaction_id': existing_payment.transaction_id, 'payment': existing_payment})

    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        transaction_id = request.POST.get('transaction_id')
        if not payment_method or not transaction_id:
            messages.error(request, 'Please enter payment details.')
            return render(request, 'payment.html', {'booking': booking})
        payment = Payment.objects.create(booking=booking, amount=booking.total_amount, payment_method=payment_method, transaction_id=transaction_id, payment_status='SUCCESS')
        booking.status = 'CONFIRMED'
        booking.save()
        return render(request, 'payment-success.html', {'booking': booking, 'payment_method': payment_method, 'transaction_id': transaction_id, 'payment': payment})

    return render(request, 'payment.html', {'booking': booking})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    existing_cancellation = Cancellation.objects.filter(booking=booking).first()
    if existing_cancellation:
        return render(request, 'cancellation-success.html', {'booking': booking, 'cancellation': existing_cancellation})

    if request.method == 'POST':
        reason = request.POST.get('reason', '').strip()
        if not reason:
            messages.error(request, 'Please enter cancellation reason.')
            return render(request, 'cancel-booking.html', {'booking': booking})
        refund_amount = booking.total_amount
        cancellation = Cancellation.objects.create(booking=booking, reason=reason, refund_amount=refund_amount, status='REQUESTED')
        booking.status = 'CANCELLED'
        booking.save()
        return render(request, 'cancellation-success.html', {'booking': booking, 'cancellation': cancellation})

    return render(request, 'cancel-booking.html', {'booking': booking})