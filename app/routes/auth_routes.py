from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.schemas.user_schema import UserRegister, UserLogin
from app.schemas.otp_schema import VerifyRegisterOTP, ForgotPasswordRequest, ResetPasswordRequest
from app.services.auth_service import (
    register_user,
    verify_register_otp,
    login_user,
    forgot_password,
    reset_password
)

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post( "/register",status_code=status.HTTP_201_CREATED)
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):
    return register_user(db, user)


@router.post(
    "/verify-register-otp",
    status_code=status.HTTP_200_OK
)
def verify_otp(
    data: VerifyRegisterOTP,
    db: Session = Depends(get_db)
):
    return verify_register_otp(db, data)


@router.post(
    "/login",
    status_code=status.HTTP_200_OK
)
def login(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    return login_user(db, user)


@router.post(
    "/forgot-password",
    status_code=status.HTTP_200_OK
)
def forgot(
    data: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):
    return forgot_password(db, data)


@router.post(
    "/reset-password",
    status_code=status.HTTP_200_OK
)
def reset(
    data: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    return reset_password(db, data)