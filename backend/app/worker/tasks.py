import os
from app.worker.celery_app import celery_app
from app.pipeline.orchestrator import run_pipeline
from app.config import settings

@celery_app.task(bind=True, max_retries=2)
def process_image(self, input_path: str, image_id: str):
    try:
        os.makedirs(settings.OUTPUT_DIR, exist_ok=True)
        output_path = os.path.join(settings.OUTPUT_DIR, f"{image_id}_out.jpg")
        report = run_pipeline(input_path, output_path, image_id)
        return {"image_id": image_id, "output_path": output_path, "report": report}
    except Exception as exc:
        raise self.retry(exc=exc, countdown=5)