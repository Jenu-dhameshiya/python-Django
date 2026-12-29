from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('schedule/', views.schedule_list, name='schedule_list'),
    path('search-result/', views.search_result, name='search_result'),
    path('book-seat/<int:schedule_id>/', views.book_seat, name='book_seat'),
    path('booking-details/<int:schedule_id>/', views.booking_details, name='booking_details'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('payment/<int:booking_id>/', views.payment, name='payment'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
]