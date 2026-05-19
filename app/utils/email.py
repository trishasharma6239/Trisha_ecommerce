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
        raise ValueError(f"Email credentials missing. EMAIL={EMAIL}, PASSWORD={'*' * len(PASSWORD) if PASSWORD else 'None'}")

    try:
        subject = "Your OTP Code"
        body = f"Your OTP is {otp}"

        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = EMAIL
        msg["To"] = to_email

        print(f"Connecting to {EMAIL_HOST}:{EMAIL_PORT}")  # DEBUG
        server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
        server.starttls()
        print(f"Logging in as {EMAIL}")  # DEBUG
        server.login(EMAIL, PASSWORD)
        server.sendmail(EMAIL, to_email, msg.as_string())
        server.quit()
        print(f"Email sent to {to_email}")  # DEBUG
    except Exception as e:
        print(f"EMAIL ERROR: {type(e).__name__}: {e}")  # DEBUG
        raise