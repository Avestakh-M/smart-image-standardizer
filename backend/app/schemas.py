from pydantic import BaseModel
from typing import Optional, Dict, Any

class UploadResponse(BaseModel):
    task_id: str
    status: str = "queued"

class TaskStatus(BaseModel):
    task_id: str
    status: str
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None

class ReviewAction(BaseModel):
    action: str  # "approve" یا "reject"