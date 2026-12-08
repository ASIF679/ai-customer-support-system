
from uuid import UUID

from sqlalchemy import (
    String, ForeignKey, Index
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, UUIDMixin, TimestampMixin


class TicketEvent(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "ticket_events"

    ticket_id: Mapped[UUID] = mapped_column(
        ForeignKey("tickets.id", ondelete="RESTRICT"),
        nullable=False
    )

    actor_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )

    event_type: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    old_value: Mapped[dict | None] = mapped_column(
        JSONB, nullable=True
    )

    new_value: Mapped[dict | None] = mapped_column(
        JSONB, nullable=True
    )

    details: Mapped[dict] = mapped_column(
        JSONB, nullable=False, default=dict
    )

    ticket = relationship(
        "Ticket",
        back_populates="events"
    )

    actor = relationship("User")

    __table_args__ = (
        Index(
            "ix_ticket_events_ticket_created",
            "ticket_id",
            "created_at"
        ),
    )
