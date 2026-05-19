from pydantic import (
    BaseModel,
    EmailStr,
    Field
)

from app.enums.user_enum import UserRole


class UserRegister(BaseModel):

    name: str = Field(
        min_length=2,
        max_length=50
    )

    email: EmailStr

    phone: str = Field(
        pattern="^[0-9]{10}$"
    )

    password: str = Field(
        min_length=6,
        max_length=20
    )

    role: UserRole


class UserLogin(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=6,
        max_length=20
    )


class UserResponse(BaseModel):

    id: str

    name: str

    email: EmailStr

    phone: str

    role: UserRole

    is_verified: bool

    is_active: bool

    class Config:
        from_attributes = True