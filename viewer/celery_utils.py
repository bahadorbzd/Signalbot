from django_celery_beat.models import IntervalSchedule, PeriodicTask
from django.conf import settings
import json


def setup_fetch_task_schedule():
    print("setup_fetch_task_schedule started")
    delay_seconds = getattr(settings, 'FETCH_DELAY_SECONDS', 300)

    interval, created = IntervalSchedule.objects.get_or_create(
        every=delay_seconds,
        period=IntervalSchedule.SECONDS
    )

    task_name = 'viewer.tasks.fetch_all_markets'
    task, created = PeriodicTask.objects.get_or_create(
        name='Fetch KuCoin Markets Periodic Task',
        defaults={
            'interval': interval,
            'task': task_name,
            'args': json.dumps([]),
        }
    )
    if not created:
        task.interval = interval
        task.save()

