from django.shortcuts import render, redirect, get_object_or_404
from .models import Event
from django.utils import timezone
from datetime import datetime
from .forms import EventForm 

def home(request):
    events = Event.objects.all().order_by('date', 'time')
    return render(request, 'events/home.html', {'events': events})

def add_event(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = EventForm()

    return render(request, "events/add_event.html", {"form": form})



def delete_event(request, id):
    event = Event.objects.get(id=id)
    event.delete()
    return redirect('home')


def update_event(request, id):
    event = get_object_or_404(Event, id=id)

    if request.method == "POST":
        event.title = request.POST.get("title")
        event.description=request.POST.get("discription")
        event.date = request.POST.get("date")
        event.time = request.POST.get("time")

        reminder_str = request.POST.get("reminder_time")

        if reminder_str:
            naive_dt = datetime.strptime(reminder_str, "%Y-%m-%dT%H:%M")
            aware_dt = timezone.make_aware(naive_dt)
            event.reminder_time = aware_dt

        event.save()
        return redirect('/')

    return render(request, "events/edit.html", {"event": event})
