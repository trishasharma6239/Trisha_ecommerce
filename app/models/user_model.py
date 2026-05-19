import uuid, time 

from sqlalchemy import Column, String, Boolean, Enum, DateTime, Integer
from app.config.database import Base
from app.enums.user_enum import UserRole


class User(Base):
    __tablename__ = "users"

    id = Column(
        String(36),
        primary_key=True,
        index=True,
        default=lambda: str(uuid.uuid4())
    )

    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    phone = Column(String(15), unique=True, nullable=False)
    password = Column(String, nullable=False)

    role = Column(Enum(UserRole), nullable=False)

    is_verified = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)

    created_at = Column(
    Integer,
    default=lambda: int(time.time())
)

    updated_at = Column(
    Integer,
    default=lambda: int(time.time()),
    onupdate=lambda: int(time.time())
)