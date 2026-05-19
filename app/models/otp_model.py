from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Boolean,
    DateTime,
    Enum,
    BigInteger  
)

import time
from app.config.database import Base
from app.enums.otp_enum import OTPPurpose


class OTPRequest(Base):

    __tablename__ = "otp_requests"

    id = Column(Integer, primary_key=True)

    user_id = Column(
        String(36),
        ForeignKey("users.id", ondelete="CASCADE")
    )

    otp_code = Column(String(10), nullable=False)

    purpose = Column(Enum(OTPPurpose))

    expires_at = Column(
    Integer,
    default=lambda:
    int(time.time()) + (5 * 60)
)
    
    is_used = Column(Boolean, default=False)

    created_at = Column(BigInteger, default=lambda: int(time.time()))
    updated_at = Column(BigInteger, default=lambda: int(time.time()), onupdate=lambda: int(time.time()))

    