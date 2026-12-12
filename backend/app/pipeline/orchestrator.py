import cv2
from app.config import settings
from app.pipeline.profiler import profile_image
from app.pipeline.classical import run_classical
from app.pipeline.segmentation import segment_product, apply_background
from app.pipeline.qa import compute_qa
from app.pipeline.review_store import enqueue_for_review

def run_pipeline(input_path, output_path, image_id):
    profile = profile_image(input_path)
    img = cv2.imread(input_path)

    # ۱. پردازش کلاسیک
    classical_out = run_classical(img.copy(), profile)
    
    # ۲. جداسازی و پس‌زمینه سفید
    mask = segment_product(classical_out)
    standardized = apply_background(classical_out, mask, (255, 255, 255))

    cv2.imwrite(output_path, standardized)
    
    # ۳. ارزیابی بدون مرجع
    qa = compute_qa(output_path)

    # ۴. در صورت نیاز ارسال به صف بازبینی
    if qa["decision"] == "send_to_review":
        enqueue_for_review(image_id, {
            "task_id": image_id, "qa": qa, "profile": profile, "reviewed": False,
        })

    return {"profile": profile, "qa": qa}