import random
import smtplib
import time
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, EmailStr

import os
from dotenv import load_dotenv

load_dotenv()  # <-- Загружает .env в PyCharm, но безопасно пропускается на сервере

# Дальше идёт твой прежний код без изменений:
# SMTP_USER = os.environ.get("SMTP_USER") ...

app = FastAPI(title="Vchat Mail Server")

# Берём секреты из настроек сервера (на GitHub их не будет!)
SMTP_USER = os.environ.get("SMTP_USER")  # Твоя почта @mail.ru
SMTP_PASS = os.environ.get("SMTP_PASS")  # Пароль для внешнего приложения Mail.ru
API_SECRET = os.environ.get("API_SECRET")  # Придумай любой длинный пароль для связи с приложением

# Временное хранилище кодов в оперативной памяти:
# { "user@email.com": {"code": "123456", "expires": 1700000000, "last_sent": 1700000000, "attempts": 0} }
otp_storage = {}


class EmailRequest(BaseModel):
    email: EmailStr


class VerifyRequest(BaseModel):
    email: EmailStr
    code: str


def send_mail_ru(to_email: str, code: str):
    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"{code} — ваш код подтверждения Vchat"
    msg["From"] = f"Vchat Security <{SMTP_USER}>"
    msg["To"] = to_email

    html = f"""
    <div style="font-family: Arial, sans-serif; background-color: #0A0D14; color: #F4F6FA; padding: 24px; border-radius: 16px;">
        <h2 style="color: #00E5FF; margin-top: 0;">Vchat Приватность</h2>
        <p>Ваш одноразовый код для подтверждения почты:</p>
        <div style="font-size: 32px; font-weight: bold; letter-spacing: 6px; color: #00E5FF; background: #171C2B; padding: 14px 20px; border-radius: 12px; display: inline-block;">
            {code}
        </div>
        <p style="color: #8E9BB0; font-size: 13px; margin-top: 18px;">Код действует 10 минут. Никому не сообщайте его.</p>
    </div>
    """
    msg.attach(MIMEText(html, "html"))

    with smtplib.SMTP_SSL("smtp.mail.ru", 465, timeout=15) as server:
        server.login(SMTP_USER, SMTP_PASS)
        server.sendmail(SMTP_USER, to_email, msg.as_string())


@app.get("/")
def health_check():
    return {"status": "Vchat Mail Server is running"}


@app.post("/send-otp")
def send_otp(req: EmailRequest, x_api_key: str = Header(None)):
    if not API_SECRET or x_api_key != API_SECRET:
        raise HTTPException(status_code=403, detail="Invalid API Key")

    clean_email = req.email.strip().lower()
    now = time.time()

    # Защита от спама: не чаще 1 раза в 60 секунд на одну почту
    record = otp_storage.get(clean_email)
    if record and (now - record["last_sent"] < 60):
        raise HTTPException(status_code=429, detail="Wait 60 seconds before resending")

    code = f"{random.randint(100000, 999999)}"

    try:
        send_mail_ru(clean_email, code)
    except Exception as e:
        print("SMTP Error:", e)
        raise HTTPException(status_code=500, detail="Failed to send email")

    otp_storage[clean_email] = {
        "code": code,
        "expires": now + 600,  # 10 минут
        "last_sent": now,
        "attempts": 0
    }
    return {"ok": True}


@app.post("/verify-otp")
def verify_otp(req: VerifyRequest, x_api_key: str = Header(None)):
    if not API_SECRET or x_api_key != API_SECRET:
        raise HTTPException(status_code=403, detail="Invalid API Key")

    clean_email = req.email.strip().lower()
    record = otp_storage.get(clean_email)

    if not record:
        raise HTTPException(status_code=400, detail="Code not requested")

    if time.time() > record["expires"]:
        del otp_storage[clean_email]
        raise HTTPException(status_code=400, detail="Code expired")

    record["attempts"] += 1
    if record["attempts"] > 5:
        del otp_storage[clean_email]
        raise HTTPException(status_code=400, detail="Too many attempts")

    if record["code"] != req.code.strip():
        raise HTTPException(status_code=400, detail="Wrong code")

    # Код верный — удаляем его, чтобы нельзя было использовать повторно
    del otp_storage[clean_email]
    return {"verified": True}
