from django import forms
from django.utils import timezone
from .models import Booking, PickupLocation


class BookingForm(forms.ModelForm):
    """Form for creating a new booking — the scheduling form."""

    class Meta:
        model = Booking
        fields = [
            'bike', 'rental_date', 'time_slot', 'duration_hours', 'location',
            'addon_helmet', 'addon_lock', 'addon_basket', 'addon_lights', 'notes',
        ]
        widgets = {
            'rental_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-input'}),
            'time_slot': forms.Select(attrs={'class': 'form-input'}),
            'duration_hours': forms.Select(attrs={'class': 'form-input'}),
            'bike': forms.Select(attrs={'class': 'form-input'}),
            'location': forms.Select(attrs={'class': 'form-input'}),
            'notes': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }

    def clean_rental_date(self):
        rental_date = self.cleaned_data['rental_date']
        if rental_date < timezone.localdate():
            raise forms.ValidationError("You can't book a date in the past.")
        return rental_date

    def clean(self):
        cleaned_data = super().clean()
        bike = cleaned_data.get('bike')
        rental_date = cleaned_data.get('rental_date')
        time_slot = cleaned_data.get('time_slot')

        if bike and rental_date and time_slot:
            clash = Booking.objects.filter(
                bike=bike,
                rental_date=rental_date,
                time_slot=time_slot,
                status__in=['pending', 'confirmed'],
            )
            if self.instance.pk:
                clash = clash.exclude(pk=self.instance.pk)
            if clash.exists():
                raise forms.ValidationError(
                    'That bike is already booked for the selected date and time slot. '
                    'Please choose a different time.'
                )
        return cleaned_data
