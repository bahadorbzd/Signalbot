from django.apps import AppConfig
from django.db import connections
from django.db.utils import OperationalError
import os
import sys


class ViewerConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'viewer'

    def ready(self):
        skip_cmds = {
            'test', 'pytest',
            'makemigrations', 'migrate',
            'collectstatic', 'flush', 'loaddata', 'dumpdata',
            'createsuperuser', 'shell', 'dbshell', 'inspectdb',
        }
        if any(cmd in sys.argv for cmd in skip_cmds):
            return

        if 'runserver' in sys.argv and os.environ.get('RUN_MAIN') != 'true':
            return

        try:
            with connections['default'].cursor() as cursor:
                cursor.execute("SELECT 1 FROM django_celery_beat_intervalschedule LIMIT 1;")
        except OperationalError:
            return

        from .celery_utils import setup_fetch_task_schedule
        setup_fetch_task_schedule()
