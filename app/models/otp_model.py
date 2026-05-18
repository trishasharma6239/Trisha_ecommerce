from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Boolean,
    DateTime,
    Enum
)

from datetime import datetime, timedelta

from app.config.database import Base
from app.enums.otp_enum import OTPPurpose


class OTPRequest(Base):

    __tablename__ = "otp_requests"

    id = Column(Integer, primary_key=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE")
    )

    otp_code = Column(String(10), nullable=False)

    purpose = Column(Enum(OTPPurpose))

    expires_at = Column(
        DateTime,
        default=lambda:
        datetime.utcnow() + timedelta(minutes=5)
    )

    is_used = Column(Boolean, default=False)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )