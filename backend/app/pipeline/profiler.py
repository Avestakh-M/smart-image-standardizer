import cv2
import numpy as np

def profile_image(path: str) -> dict:
    img = cv2.imread(path)
    if img is None:
        return {"error": "cannot read"}
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mean_b = float(gray.mean())
    contrast = float(gray.std())
    sharp = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    
    # محاسبه رنگ‌زدگی
    b, g, r = cv2.split(img.astype(np.float32))
    color_cast = float(abs(r.mean() - g.mean()) + abs(g.mean() - b.mean()))

    return {
        "width": img.shape[1],
        "height": img.shape[0],
        "mean_brightness": mean_b,
        "contrast": contrast,
        "sharpness": sharp,
        "color_cast": color_cast,
        "underexposed": mean_b < 80,
        "overexposed": mean_b > 180,
        "low_contrast": contrast < 40,
        "blurry": sharp < 100,
        "needs_color_correction": color_cast > 15,
    }