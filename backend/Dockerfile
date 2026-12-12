FROM python:3.11-slim-bookworm

WORKDIR /app

# نصب وابستگی‌های سیستمی: کتابخانه‌های OpenCV و سرور Redis
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    redis-server \
    && rm -rf /var/lib/apt/lists/*

# کپی و نصب پکیج‌های پایتون
COPY requirements.txt .

# ۱. تنظیم سرور آینه علی‌بابا برای دانلود سریع‌تر و پایدارتر
RUN pip config set global.index-url https://mirrors.aliyun.com/pypi/simple/

# ۲. نصب نسخه سبک PyTorch (مخصوص CPU) مستقیماً از سرور رسمی پایتورچ
RUN pip install --no-cache-dir torch==2.4.0 torchvision==0.19.0 --index-url https://download.pytorch.org/whl/cpu --trusted-host download.pytorch.org

# ۳. نصب بقیه پکیج‌ها با تنظیم تعداد تلاش مجدد (Retries) در صورت قطعی اینترنت
RUN pip install --no-cache-dir --trusted-host mirrors.aliyun.com -i https://mirrors.aliyun.com/pypi/simple/ -r requirements.txt --retries 10 --timeout 120

# کپی کردن تمام کدهای بک‌اند
COPY . .

# ساخت پوشه‌های ذخیره‌سازی (برای محیط لوکال و Hugging Face)
RUN mkdir -p /data/uploads /data/outputs /data/weights

# باز کردن پورت (Hugging Face از پورت 7860 استفاده می‌کند)
EXPOSE 7860

# دادن دسترسی اجرا به اسکریپت شروع
RUN chmod +x start.sh

# دستور نهایی برای اجرای همزمان سرویس‌ها
CMD ["./start.sh"]