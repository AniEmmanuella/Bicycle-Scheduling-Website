from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('new/', views.create_booking, name='create_booking'),
    path('confirmation/<int:pk>/', views.booking_confirmation, name='booking_confirmation'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel/<int:pk>/', views.cancel_booking, name='cancel_booking'),
]

from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('new/', views.create_booking, name='create_booking'),
    path('confirmation/<int:pk>/', views.booking_confirmation, name='booking_confirmation'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel/<int:pk>/', views.cancel_booking, name='cancel_booking'),
    path('dashboard/', views.admin_dashboard, name='dashboard'),  # ADD THIS LINE
]