
from uuid import UUID

from sqlalchemy import (
    Text, ForeignKey, Index, Boolean
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Enum as SAEnum

from backend.app.database.base import Base, UUIDMixin, TimestampMixin
from backend.app.models.enums import MessageType


class TicketMessage(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "ticket_messages"

    ticket_id: Mapped[UUID] = mapped_column(
        ForeignKey("tickets.id", ondelete="CASCADE"),
        nullable=False
    )

    sender_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )

    message: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    message_type: Mapped[MessageType] = mapped_column(
        SAEnum(
            MessageType,
            name="message_type",
            native_enum=False,
            create_constraint=True,
            values_callable=lambda x: [e.value for e in x]
        ),
        nullable=False
    )

    is_internal: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False
    )

    ticket = relationship(
        "Ticket",
        back_populates="messages"
    )

    sender = relationship("User")

    __table_args__ = (
        Index(
            "ix_messages_ticket_created",
            "ticket_id",
            "created_at"
        ),
    )
