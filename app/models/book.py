from sqlalchemy import Column, Integer, String, Text, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base
import uuid
from enum import Enum

Base = declarative_base()

class BookStatus(str, Enum):
    AVAILABLE = "available"
    ISSUED = "issued"

class Book(Base):
    __tablename__ = "books"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    title = Column(String(200), nullable=False, index=True)
    author = Column(String(100), nullable=False, index=True)
    description = Column(Text, nullable=True)
    status = Column(SQLEnum(BookStatus), nullable=False, default=BookStatus.AVAILABLE)
    year = Column(Integer, nullable=False)