from django.apps import AppConfig
import os

class EventsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'events'

    def ready(self):
        if os.environ.get('RUN_MAIN') == 'true':  # prevents double run
            from .scheduler import start
            start()
