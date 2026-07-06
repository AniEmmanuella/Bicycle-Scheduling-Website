from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Bike


def home(request):
    """Landing page — shows a few featured bikes."""
    featured_bikes = Bike.objects.filter(is_available=True)[:3]
    context = {
        'featured_bikes': featured_bikes,
    }
    return render(request, 'bikes/home.html', context)


def catalog(request):
    """Bike catalog with search, type filter, and sort."""
    bikes = Bike.objects.all()

    search_query = request.GET.get('q', '').strip()
    bike_type = request.GET.get('type', '')
    sort_by = request.GET.get('sort', '')
    available_only = request.GET.get('available', '')

    if search_query:
        bikes = bikes.filter(
            Q(name__icontains=search_query) | Q(description__icontains=search_query)
        )

    if bike_type:
        bikes = bikes.filter(bike_type=bike_type)

    if available_only:
        bikes = bikes.filter(is_available=True)

    if sort_by == 'price_asc':
        bikes = bikes.order_by('price_per_hour')
    elif sort_by == 'price_desc':
        bikes = bikes.order_by('-price_per_hour')
    elif sort_by == 'rating':
        bikes = bikes.order_by('-rating')
    elif sort_by == 'name':
        bikes = bikes.order_by('name')

    context = {
        'bikes': bikes,
        'bike_types': Bike.BIKE_TYPES,
        'search_query': search_query,
        'selected_type': bike_type,
        'selected_sort': sort_by,
        'available_only': available_only,
    }
    return render(request, 'bikes/catalog.html', context)


def bike_detail(request, pk):
    """Single bike detail page with related bikes."""
    bike = get_object_or_404(Bike, pk=pk)
    related_bikes = Bike.objects.filter(bike_type=bike.bike_type).exclude(pk=bike.pk)[:3]

    context = {
        'bike': bike,
        'related_bikes': related_bikes,
    }
    return render(request, 'bikes/bike_detail.html', context)
