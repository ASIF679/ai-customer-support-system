
from sqlalchemy import String, Text, Boolean, Index, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from backend.app.database.base import Base, UUIDMixin, TimestampMixin

class Department(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "departments"

    name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    tickets = relationship(
        "Ticket",
        back_populates="department"
    )

    __table_args__ = (
        Index(
            "uq_departments_name_lower",
            func.lower(name),
            unique=True
        ),
    )
