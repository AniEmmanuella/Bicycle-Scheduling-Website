from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import BookingForm
from .models import Booking
from bikes.models import Bike


@login_required
def create_booking(request):
    """Create a new booking. Pre-fills the bike if ?bike=<id> is passed."""
    initial = {}
    preselect_bike_id = request.GET.get('bike')
    if preselect_bike_id:
        initial['bike'] = preselect_bike_id

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.status = 'confirmed'
            booking.save()
            messages.success(
                request,
                f'Booking confirmed! Your reference is {booking.booking_ref}.'
            )
            return redirect('bookings:booking_confirmation', pk=booking.pk)
    else:
        form = BookingForm(initial=initial)

    context = {
        'form': form,
        'bikes': Bike.objects.filter(is_available=True),
    }
    return render(request, 'bookings/create_booking.html', context)


@login_required
def booking_confirmation(request, pk):
    """Show the confirmation screen for a completed booking."""
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'bookings/confirmation.html', {'booking': booking})


@login_required
def my_bookings(request):
    """Personal dashboard — shows only the logged-in user's bookings."""
    bookings = Booking.objects.filter(user=request.user).order_by('-rental_date', '-time_slot')
    context = {'bookings': bookings}
    return render(request, 'bookings/my_bookings.html', context)


@login_required
def cancel_booking(request, pk):
    """Allow a user to cancel their own pending/confirmed booking."""
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if request.method == 'POST':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, f'Booking {booking.booking_ref} has been cancelled.')
        return redirect('bookings:my_bookings')
    return render(request, 'bookings/cancel_confirm.html', {'booking': booking})
