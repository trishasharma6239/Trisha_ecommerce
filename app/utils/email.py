import os
import smtplib

from email.mime.text import MIMEText
from dotenv import load_dotenv


load_dotenv()


def _env_value(name, default=None):
    value = os.getenv(name, default)
    if value is None:
        return None
    return value.strip().strip('"').strip("'")

EMAIL_HOST = _env_value("EMAIL_HOST") or "smtp.gmail.com"
EMAIL_PORT = int(_env_value("EMAIL_PORT") or 587)
EMAIL = _env_value("EMAIL_USER")
PASSWORD = _env_value("EMAIL_PASS")


def send_otp_email(to_email, otp):
    if not EMAIL or not PASSWORD:
        raise ValueError("Email credentials are not configured properly.")

    subject = "Your OTP Code"
    body = f"Your OTP is {otp}"

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = to_email

    server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
    server.starttls()
    server.login(EMAIL, PASSWORD)
    server.sendmail(EMAIL, to_email, msg.as_string())
    server.quit()