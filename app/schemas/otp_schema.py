from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    model_validator
)


class VerifyRegisterOTP(BaseModel):

    user_id: str

    otp_code: str = Field(
        min_length=6,
        max_length=6,
        pattern="^[0-9]{6}$"
    )


class ForgotPasswordRequest(BaseModel):

    email: EmailStr


class ResetPasswordRequest(BaseModel):

    email: EmailStr

    otp_code: str = Field(
        min_length=6,
        max_length=6,
        pattern="^[0-9]{6}$"
    )

    new_password: str = Field(
        min_length=6,
        max_length=20
    )

    confirm_password: str = Field(
        min_length=6,
        max_length=20
    )

    @model_validator(mode="after")
    def validate_passwords(self):

        if self.new_password != self.confirm_password:
            raise ValueError(
                "New password and confirm password do not match"
            )

        return self