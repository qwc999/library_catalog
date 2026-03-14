import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, DateTime, Integer, JSON, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from ...core.database import Base


class Book(Base):
    """
    ** Обязательные поля: **
    - `book_id: UUID` - PrimaryKey, автогенерация
    - `title: str` - максимум 500 символов, индекс
    - `author: str` - максимум 300 символов, индекс
    - `year: int` - индекс
    - `genre: str` - максимум 100 символов, индекс
    - `pages: int`
    - `available: bool` - по умолчанию True, индекс

    ** Опциональные поля: **
    - `isbn: str | None` - UNIQUE, максимум 20 символов
    - `description: str | None` - Text без ограничения
    - `extra: dict | None` - JSON для доп.данных

    ** Timestamps: **
    - `created_at: datetime` - автоматически при создании
    - `updated_at: datetime` - автоматически при обновлении
    """
    __tablename__ = "books"

    book_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
        index=True,
    )

    # ... остальные поля
    author: Mapped[str] = mapped_column(
        String(300),
        nullable=False,
        index=True,
    )

    year: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        index=True,
    )

    genre: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    pages: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    available: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        index=True,
        default=True,
    )

    isbn: Mapped[Optional[str]] = mapped_column(
        String(20),
        unique=True,
        nullable=True,
    )

    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    extra: Mapped[Optional[dict]] = mapped_column(
        JSON,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate = datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<Book(id={self.book_id}, title='{self.title}')>"