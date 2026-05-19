from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.otp_model import OTPRequest
from app.utils.otp_generator import generate_otp
from app.utils.email import send_otp_email
from app.utils.logger import logger
import time


def create_and_send_otp(db: Session, user_id: int, email: str, purpose):
    try:
        otp_code = generate_otp()

        otp_obj = OTPRequest(
            user_id=user_id,
            otp_code=otp_code,
            purpose=purpose,
            expires_at=int(time.time()) + (5 * 60),            
            is_used=False
        )

        db.add(otp_obj)
        db.flush()

        send_otp_email(email, otp_code)
        db.commit()

        logger.info(f"OTP sent successfully to {email}")

        return {
            "success": True,
            "message": "OTP sent successfully"
        }

    except Exception as e:
        db.rollback()
        logger.exception("Error while sending OTP")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to send OTP"
        )


def verify_otp_code(db: Session, user_id: int, otp_code: str, purpose):
    otp_obj = db.query(OTPRequest).filter(
        OTPRequest.user_id == user_id,
        OTPRequest.otp_code == otp_code,
        OTPRequest.purpose == purpose,
        OTPRequest.is_used == False
    ).order_by(OTPRequest.id.desc()).first()

    if not otp_obj:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid OTP"
        )

    if otp_obj.expires_at < int(time.time()):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="OTP expired"
        )

    otp_obj.is_used = True
    db.commit()

    return True