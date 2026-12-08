from uuid import UUID
from decimal import Decimal

from sqlalchemy import (
    String, ForeignKey, Index, Boolean,
    Numeric, CheckConstraint, Text
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.database.base import Base, UUIDMixin, TimestampMixin

class AIAnalysis(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "ai_analyses"

    ticket_id: Mapped[UUID] = mapped_column(
        ForeignKey("tickets.id", ondelete="CASCADE"),
        nullable=False
    )

    provider: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    model_name: Mapped[str] = mapped_column(
        String(150), nullable=False
    )

    prompt_version: Mapped[str] = mapped_column(
        String(50), nullable=False
    )

    category: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    priority: Mapped[str | None] = mapped_column(
        String(30), nullable=True
    )

    sentiment: Mapped[str | None] = mapped_column(
        String(30), nullable=True
    )

    confidence: Mapped[Decimal | None] = mapped_column(
        Numeric(5, 4), nullable=True
    )

    suggested_response: Mapped[str | None] = mapped_column(
        Text, nullable=True
    )

    analysis_output: Mapped[dict] = mapped_column(
        JSONB, nullable=False, default=dict
    )

    is_latest: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    ticket = relationship(
        "Ticket",
        back_populates="analyses"
    )

    __table_args__ = (
        CheckConstraint(
            "confidence IS NULL OR "
            "(confidence >= 0 AND confidence <= 1)",
            name="ck_ai_analysis_confidence"
        ),
        Index(
            "ix_ai_analysis_ticket_created",
            "ticket_id",
            "created_at"
        ),
        Index(
            "uq_ai_analysis_latest",
            "ticket_id",
            unique=True,
            postgresql_where=(is_latest.is_(True))
        ),
    )
