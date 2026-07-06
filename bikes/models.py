from django.db import models


class Bike(models.Model):
    """A single bicycle available for rental at Tazanco Cycles."""

    BIKE_TYPES = [
        ('road', 'Road'),
        ('mountain', 'Mountain'),
        ('city', 'City'),
        ('hybrid', 'Hybrid'),
        ('kids', 'Kids'),
    ]

    name = models.CharField(max_length=100)
    bike_type = models.CharField(max_length=20, choices=BIKE_TYPES, default='city')
    description = models.TextField(blank=True)

    price_per_hour = models.DecimalField(max_digits=8, decimal_places=2)

    frame = models.CharField(max_length=100, blank=True)
    gears = models.CharField(max_length=100, blank=True)
    brakes = models.CharField(max_length=100, blank=True)
    wheel_size = models.CharField(max_length=50, blank=True)
    weight = models.CharField(max_length=50, blank=True)
    max_load = models.CharField(max_length=50, blank=True)

    rating = models.DecimalField(max_digits=2, decimal_places=1, default=4.5)
    image = models.ImageField(upload_to='bikes/', blank=True, null=True)
    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class BikeFeature(models.Model):
    """A single feature/highlight tag attached to a bike (e.g. 'Carbon Frame')."""
    bike = models.ForeignKey(Bike, related_name='features', on_delete=models.CASCADE)
    label = models.CharField(max_length=60)

    def __str__(self):
        return self.label
