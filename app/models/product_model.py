from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    Text,
    ForeignKey,
    Boolean,
    DateTime
)

from datetime import datetime
import time
from app.config.database import Base


class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True)

    store_id = Column(Integer, nullable=False)

    category_id = Column(Integer, nullable=False)

    name = Column(String(150), nullable=False)

    description = Column(Text)

    price = Column(Numeric(10, 2))

    stock = Column(Integer)

    image_url = Column(Text)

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