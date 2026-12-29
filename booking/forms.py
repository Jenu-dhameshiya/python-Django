from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import (
    Bus,
    Route,
    Schedule,
    Seat,
    Booking,
    Payment,
    Cancellation
)


# =========================
# USER REGISTRATION FORM
# =========================

class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter Email'
            }
        )
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2'
        ]

        widgets = {
            'username': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Username'
                }
            ),
        }


# =========================
# BUS SEARCH FORM
# =========================

class BusSearchForm(forms.Form):

    source = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'From'
            }
        )
    )

    destination = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'To'
            }
        )
    )

    travel_date = forms.DateField(
        required=False,
        widget=forms.DateInput(
            attrs={
                'class': 'form-control',
                'type': 'date'
            }
        )
    )


# =========================
# PASSENGER BOOKING FORM
# =========================

class BookingForm(forms.Form):

    passenger_name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Passenger Name'
            }
        )
    )

    passenger_age = forms.IntegerField(
        min_value=1,
        max_value=100,
        widget=forms.NumberInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Age'
            }
        )
    )

    passenger_gender = forms.ChoiceField(
        choices=[
            ('Male', 'Male'),
            ('Female', 'Female'),
            ('Other', 'Other'),
        ],
        widget=forms.Select(
            attrs={
                'class': 'form-control'
            }
        )
    )


# =========================
# PAYMENT FORM
# =========================

class PaymentForm(forms.ModelForm):

    class Meta:
        model = Payment
        fields = [
            'payment_method'
        ]

        widgets = {
            'payment_method': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            )
        }


# =========================
# CANCELLATION FORM
# =========================

class CancellationForm(forms.ModelForm):

    class Meta:
        model = Cancellation
        fields = [
            'reason'
        ]

        widgets = {
            'reason': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Enter cancellation reason'
                }
            )
        }


# =========================
# BUS FORM - ADMIN/STAFF
# =========================

class BusForm(forms.ModelForm):

    class Meta:
        model = Bus
        fields = [
            'bus_number',
            'bus_name',
            'bus_type',
            'total_seats',
            'is_active'
        ]

        widgets = {
            'bus_number': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'bus_name': forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'bus_type': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'total_seats': forms.NumberInput(
                attrs={
                    'class': 'form-control'
                }
            ),

            'is_active': forms.CheckboxInput(
                attrs={
                    'class': 'form-check-input'
                }
            ),
        }


# =========================
# ROUTE FORM
# =========================

class RouteForm(forms.ModelForm):

    class Meta:
        model = Route
        fields = [
            'source',
            'destination',
            'distance',
            'duration'
        ]

        widgets = {
            'source': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Source'
                }
            ),

            'destination': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Destination'
                }
            ),

            'distance': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Distance in KM'
                }
            ),

            'duration': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Example: 5 hours'
                }
            ),
        }


# =========================
# SCHEDULE FORM
# =========================

class ScheduleForm(forms.ModelForm):

    class Meta:
        model = Schedule
        fields = [
            'bus',
            'route',
            'travel_date',
            'departure_time',
            'arrival_time',
            'fare'
        ]

        widgets = {
            'bus': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'route': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'travel_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),

            'departure_time': forms.TimeInput(
                attrs={
                    'class': 'form-control',
                    'type': 'time'
                }
            ),

            'arrival_time': forms.TimeInput(
                attrs={
                    'class': 'form-control',
                    'type': 'time'
                }
            ),

            'fare': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Fare'
                }
            ),
        }


# =========================
# SEAT FORM
# =========================

class SeatForm(forms.ModelForm):

    class Meta:
        model = Seat
        fields = [
            'bus',
            'seat_number',
            'seat_type'
        ]

        widgets = {
            'bus': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'seat_number': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Example: A1'
                }
            ),

            'seat_type': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),
        }