from typing import Dict

# ذخیره در حافظه (در نسخه دمو)
_queue: Dict[str, dict] = {}

def enqueue_for_review(task_id, payload):
    _queue[task_id] = payload

def list_queue():
    return [v for v in _queue.values() if not v.get("reviewed")]

def submit_action(task_id, action):
    if task_id not in _queue:
        return False
    _queue[task_id]["review_action"] = action
    _queue[task_id]["reviewed"] = True
    return True