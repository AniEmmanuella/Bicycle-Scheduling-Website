from django.contrib import admin
from .models import Booking, PickupLocation


@admin.register(PickupLocation)
class PickupLocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'address')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'booking_ref', 'user', 'bike', 'rental_date', 'time_slot',
        'duration_hours', 'status', 'grand_total',
    )
    list_filter = ('status', 'rental_date', 'bike__bike_type')
    search_fields = ('booking_ref', 'user__username', 'bike__name')
    readonly_fields = ('booking_ref', 'created_at')
