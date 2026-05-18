from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user_model import User
from app.enums.otp_enum import OTPPurpose

from app.schemas.user_schema import UserRegister, UserLogin
from app.schemas.otp_schema import VerifyRegisterOTP, ForgotPasswordRequest, ResetPasswordRequest

from app.utils.security import hash_password, verify_password
from app.utils.jwt_handler import create_access_token
from app.utils.logger import logger

from app.services.otp_service import create_and_send_otp, verify_otp_code


def register_user(db: Session, user: UserRegister):
    try:
        existing_user = db.query(User).filter(
            (User.email == user.email) |
            (User.phone == user.phone)
        ).first()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email or phone already registered"
            )

        new_user = User(
            name=user.name,
            email=user.email,
            phone=user.phone,
            password=hash_password(user.password),
            is_verified=False,
            is_active=True
        )

        db.add(new_user)
        db.flush()

        create_and_send_otp(
            db=db,
            user_id=new_user.id,
            email=new_user.email,
            purpose=OTPPurpose.REGISTER
        )

        db.commit()
        db.refresh(new_user)

        logger.info(f"User registered: {new_user.email}")

        return {
            "success": True,
            "message": "Registration successful. OTP sent to email.",
            "user_id": new_user.id
        }

    except HTTPException:
        raise

    except Exception:
        db.rollback()
        logger.exception("Registration failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed"
        )


def verify_register_otp(db: Session, data: VerifyRegisterOTP):
    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    verify_otp_code(
        db=db,
        user_id=user.id,
        otp_code=data.otp_code,
        purpose=OTPPurpose.REGISTER
    )

    user.is_verified = True
    db.commit()

    logger.info(f"User verified: {user.email}")

    return {
        "success": True,
        "message": "OTP verified successfully"
    }


def login_user(db: Session, user: UserLogin):
    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invalid email or password"
        )

    if not verify_password(user.password, db_user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if db_user.is_verified is False:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Please verify your email first"
        )

    if db_user.is_active is False:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )

    access_token = create_access_token(
        data={
            "sub": db_user.email,
            "user_id": db_user.id
        }
    )

    logger.info(f"User logged in: {db_user.email}")

    return {
        "success": True,
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer"
    }


def forgot_password(db: Session, data: ForgotPasswordRequest):
    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    create_and_send_otp(
        db=db,
        user_id=user.id,
        email=user.email,
        purpose=OTPPurpose.FORGOT_PASSWORD
    )

    logger.info(f"Forgot password OTP sent: {user.email}")

    return {
        "success": True,
        "message": "Password reset OTP sent to email"
    }


def reset_password(db: Session, data: ResetPasswordRequest):
    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    if data.new_password != data.confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password and confirm password do not match"
        )

    verify_otp_code(
        db=db,
        user_id=user.id,
        otp_code=data.otp_code,
        purpose=OTPPurpose.FORGOT_PASSWORD
    )

    user.password = hash_password(data.new_password)
    db.commit()

    logger.info(f"Password reset successfully: {user.email}")

    return {
        "success": True,
        "message": "Password reset successfully"
    }