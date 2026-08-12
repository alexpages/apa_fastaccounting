from datetime import datetime
from typing import Optional

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql.schema import ForeignKey

from .session import Base

class Upload(Base):
    __tablename__ = "upload"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    timestamp: Mapped[datetime] = mapped_column()

class OcrResult(Base):
    __tablename__ = "ocr_result"
    id: Mapped[int] = mapped_column(primary_key=True)
    date: Mapped[Optional[datetime]] = mapped_column()
    amount: Mapped[str] = mapped_column()
    tel: Mapped[Optional[str]] = mapped_column()
    issuer: Mapped[str] = mapped_column()
    upload_id: Mapped[int] = mapped_column(ForeignKey("upload.id"))
    page_number: Mapped[int] = mapped_column()
    raw_json: Mapped[str] = mapped_column()
