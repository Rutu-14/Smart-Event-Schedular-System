from django import forms
from .models import Event
from django.utils import timezone
from datetime import datetime

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'time', 'reminder_time']
        widgets = {
            'reminder_time': forms.DateTimeInput(attrs={'type': 'datetime-local'})
        }

    # Convert datetime-local (naive) → aware
    def clean_reminder_time(self):
        reminder = self.cleaned_data.get('reminder_time')
        if reminder:
            if timezone.is_naive(reminder):
                reminder = timezone.make_aware(reminder)
        return reminder
