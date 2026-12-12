import os
import glob
import uuid
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from app.config import settings
from app.schemas import UploadResponse, TaskStatus, ReviewAction
from app.worker.tasks import process_image
from app.worker.celery_app import celery_app
from app.pipeline.review_store import list_queue, submit_action

router = APIRouter()

@router.post("/upload", response_model=UploadResponse)
async def upload_image(file: UploadFile = File(...)):
    if file.content_type not in ("image/jpeg", "image/png", "image/webp"):
        raise HTTPException(400, "Unsupported format")
    
    image_id = str(uuid.uuid4())
    ext = os.path.splitext(file.filename)[1] or ".jpg"
    path = os.path.join(settings.UPLOAD_DIR, f"{image_id}{ext}")
    
    with open(path, "wb") as f:
        f.write(await file.read())
        
    task = process_image.delay(path, image_id)
    return UploadResponse(task_id=task.id)

@router.get("/status/{task_id}", response_model=TaskStatus)
def get_status(task_id: str):
    res = celery_app.AsyncResult(task_id)
    if res.state == "PENDING":
        return TaskStatus(task_id=task_id, status="pending")
    if res.state == "FAILURE":
        return TaskStatus(task_id=task_id, status="failed", error=str(res.info))
    if res.state == "SUCCESS":
        return TaskStatus(task_id=task_id, status="success", result=res.result)
    return TaskStatus(task_id=task_id, status=res.state.lower())

@router.get("/result/{task_id}")
def download_result(task_id: str):
    candidates = [
        os.path.join(settings.OUTPUT_DIR, f)
        for f in os.listdir(settings.OUTPUT_DIR)
        if f.startswith(task_id) and f.endswith(".jpg")
    ] if os.path.isdir(settings.OUTPUT_DIR) else []
    
    if not candidates:
        raise HTTPException(404, "Result not found")
        
    return FileResponse(
        path=candidates[0],
        media_type="image/jpeg",
        filename=f"standardized_{task_id}.jpg",
    )

@router.get("/original/{task_id}")
def get_original(task_id: str):
    matches = glob.glob(os.path.join(settings.UPLOAD_DIR, f"{task_id}.*"))
    if not matches:
        raise HTTPException(404, "Original not found")
    return FileResponse(matches[0], media_type="image/*")

@router.get("/review/queue")
def get_review_queue():
    return list_queue()

@router.post("/review/{task_id}")
def submit_review(task_id: str, body: ReviewAction):
    ok = submit_action(task_id, body.action)
    if not ok:
        raise HTTPException(404, "Task not in review queue")
    return {"task_id": task_id, "action": body.action}