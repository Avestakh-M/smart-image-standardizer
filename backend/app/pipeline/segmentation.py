import numpy as np
import cv2
from rembg import remove, new_session

_session = None

def _get_session():
    global _session
    if _session is None:
        _session = new_session("u2net")
    return _session

def segment_product(img):
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    pil_bytes = cv2.imencode(".png", cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))[1].tobytes()
    out = remove(pil_bytes, session=_get_session(), only_mask=True)
    mask = cv2.imdecode(np.frombuffer(out, np.uint8), cv2.IMREAD_GRAYSCALE)
    return (mask > 127).astype(np.uint8) * 255

def apply_background(img, mask, bg_color=(255, 255, 255)):
    out = img.copy()
    bg = np.full_like(img, bg_color, dtype=np.uint8)
    out[mask == 0] = bg[mask == 0]
    return out