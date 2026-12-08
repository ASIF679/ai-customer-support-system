
from uuid import UUID
from datetime import datetime

from sqlalchemy import (
    String,
    ForeignKey,
    Index,
    DateTime,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.database.base import Base, UUIDMixin


class TicketEvent(Base, UUIDMixin):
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
        String(100),
        nullable=False
    )

    old_value: Mapped[dict | None] = mapped_column(
        JSONB,
        nullable=True
    )

    new_value: Mapped[dict | None] = mapped_column(
        JSONB,
        nullable=True
    )

    details: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False,
        default=dict
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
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
