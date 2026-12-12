import cv2
import torch
import pyiqa

_device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
_brisque = pyiqa.create_metric("brisque", device=_device)
_niqe = pyiqa.create_metric("niqe", device=_device)

def compute_qa(img_path: str) -> dict:
    img = cv2.imread(img_path)
    if img is None:
        return {"error": "cannot read"}
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB).astype("float32") / 255.0
    tensor = torch.from_numpy(rgb).permute(2, 0, 1).unsqueeze(0).to(_device)
    
    with torch.no_grad():
        b = float(_brisque(tensor).item())
        n = float(_niqe(tensor).item())
        
    passed = b < 40.0 and n < 5.0
    return {
        "brisque": b,
        "niqe": n,
        "passed": passed,
        "decision": "auto_accept" if passed else "send_to_review",
    }