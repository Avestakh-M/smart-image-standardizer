import os
from celery import Celery

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "avestakh",
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=['app.worker.tasks']  # 👈 این خط به Celery می‌گوید تسک‌ها کجا هستند
)
celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    task_track_started=True,
)