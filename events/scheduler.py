from apscheduler.schedulers.background import BackgroundScheduler
from django.utils import timezone
from .models import Event
import smtplib

def check_reminders():
    now = timezone.now()
    events = Event.objects.filter(reminder_time__lte=now)

    for event in events:
        send_email(event.title)
        event.delete()

def send_email(title):
    sender = "Sender@gmail.com"
    receiver = "receiver@gmail.com"
    password = "App Password"  

    message = f"Subject: Event Reminder\n\nReminder: {title}"

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receiver, message)
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print("Error:", e)

def start():
    scheduler = BackgroundScheduler()
    scheduler.add_job(check_reminders, 'interval', minutes=1)
    scheduler.start()
