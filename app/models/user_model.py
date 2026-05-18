from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Enum,
    DateTime
)

from datetime import datetime

from app.config.database import Base
from app.enums.user_enum import UserRole



class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(255), unique=True, nullable=False)

    phone = Column(String(15), unique=True)

    password = Column(String, nullable=False)

    role = Column(
        Enum(UserRole),
        default=UserRole.CUSTOMER
    )

    is_verified = Column(Boolean, default=False)

    is_active = Column(Boolean, default=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )