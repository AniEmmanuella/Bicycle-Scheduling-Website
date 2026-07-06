from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from bikes.models import Bike


class PickupLocation(models.Model):
    """A physical depot/location where bikes can be picked up."""
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    """
    A scheduled bike rental booking.
    This is the core 'personal scheduling' model for the assignment:
    it ties a specific user to a specific bike, date, and time slot.
    """

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    TIME_SLOTS = [
        ('07:00', '7:00 AM'),
        ('08:00', '8:00 AM'),
        ('09:00', '9:00 AM'),
        ('10:00', '10:00 AM'),
        ('11:00', '11:00 AM'),
        ('12:00', '12:00 PM'),
        ('13:00', '1:00 PM'),
        ('14:00', '2:00 PM'),
        ('15:00', '3:00 PM'),
        ('16:00', '4:00 PM'),
        ('17:00', '5:00 PM'),
        ('18:00', '6:00 PM'),
    ]

    DURATION_CHOICES = [
        (1, '1 Hour'),
        (2, '2 Hours'),
        (3, '3 Hours'),
        (4, '4 Hours'),
        (6, '6 Hours — Half Day'),
        (8, '8 Hours — Full Day'),
    ]

    user = models.ForeignKey(User, related_name='bookings', on_delete=models.CASCADE)
    bike = models.ForeignKey(Bike, related_name='bookings', on_delete=models.CASCADE)
    location = models.ForeignKey(PickupLocation, on_delete=models.SET_NULL, null=True)

    rental_date = models.DateField()
    time_slot = models.CharField(max_length=5, choices=TIME_SLOTS)
    duration_hours = models.PositiveSmallIntegerField(choices=DURATION_CHOICES, default=1)

    # Add-ons
    addon_helmet = models.BooleanField(default=False)
    addon_lock = models.BooleanField(default=False)
    addon_basket = models.BooleanField(default=False)
    addon_lights = models.BooleanField(default=False)

    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    booking_ref = models.CharField(max_length=12, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        # Prevent the same bike being double-booked for the same date+time slot
        constraints = [
            models.UniqueConstraint(
                fields=['bike', 'rental_date', 'time_slot'],
                condition=models.Q(status__in=['pending', 'confirmed']),
                name='unique_active_booking_per_slot',
            )
        ]

    def __str__(self):
        return f"{self.booking_ref} — {self.bike.name} on {self.rental_date}"

    def save(self, *args, **kwargs):
        if not self.booking_ref:
            import random
            import string
            self.booking_ref = 'TZC-' + ''.join(
                random.choices(string.ascii_uppercase + string.digits, k=6)
            )
        super().save(*args, **kwargs)

    @property
    def addon_total(self):
        """Total price of selected add-ons in Naira."""
        total = 0
        if self.addon_helmet: total += 300
        if self.addon_lock: total += 150
        if self.addon_basket: total += 200
        if self.addon_lights: total += 250
        return total

    @property
    def bike_total(self):
        return self.bike.price_per_hour * self.duration_hours

    @property
    def grand_total(self):
        return self.bike_total + self.addon_total

    def clean(self):
        """Extra validation: prevent overlapping bookings for the same bike."""
        if self.bike_id and self.rental_date and self.time_slot:
            clashing = Booking.objects.filter(
                bike=self.bike,
                rental_date=self.rental_date,
                time_slot=self.time_slot,
                status__in=['pending', 'confirmed'],
            ).exclude(pk=self.pk)
            if clashing.exists():
                raise ValidationError(
                    'This bike is already booked for that date and time slot.'
                )
