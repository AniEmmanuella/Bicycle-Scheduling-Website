from django.contrib import admin
from .models import Bike, BikeFeature


class BikeFeatureInline(admin.TabularInline):
    model = BikeFeature
    extra = 1


@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ('name', 'bike_type', 'price_per_hour', 'rating', 'is_available')
    list_filter = ('bike_type', 'is_available')
    search_fields = ('name', 'description')
    inlines = [BikeFeatureInline]
