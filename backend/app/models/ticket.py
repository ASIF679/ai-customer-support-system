
from datetime import datetime
from uuid import UUID

from sqlalchemy import (
    String, Text, ForeignKey, Index, DateTime,Index 
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Enum as SAEnum

from backend.app.database.base import Base, UUIDMixin, TimestampMixin 
from backend.app.models.enums import TicketStatus, TicketPriority, Sentiment


class Ticket(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "tickets"

    customer_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False
    )

    assigned_admin_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True
    )

    department_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("departments.id", ondelete="SET NULL"),
        nullable=True
    )

    subject: Mapped[str] = mapped_column(
        String(200), nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    category: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )

    priority: Mapped[TicketPriority] = mapped_column(
        SAEnum(
            TicketPriority,
            name="ticket_priority",
            native_enum=False,
            create_constraint=True,
            values_callable=lambda x: [e.value for e in x]
        ),
        default=TicketPriority.MEDIUM,
        nullable=False
    )

    sentiment: Mapped[Sentiment | None] = mapped_column(
        SAEnum(
            Sentiment,
            name="ticket_sentiment",
            native_enum=False,
            create_constraint=True,
            values_callable=lambda x: [e.value for e in x]
        ),
        nullable=True
    )

    status: Mapped[TicketStatus] = mapped_column(
        SAEnum(
            TicketStatus,
            name="ticket_status",
            native_enum=False,
            create_constraint=True,
            values_callable=lambda x: [e.value for e in x]
        ),
        default=TicketStatus.OPEN,
        nullable=False
    )

    last_message_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    closed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    customer = relationship(
        "User",
        foreign_keys=[customer_id],
        back_populates="tickets"
    )

    assigned_admin = relationship(
        "User",
        foreign_keys=[assigned_admin_id],
        back_populates="assigned_tickets"
    )

    department = relationship(
        "Department",
        back_populates="tickets"
    )

    messages = relationship(
        "TicketMessage",
        back_populates="ticket",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    analyses = relationship(
        "AIAnalysis",
        back_populates="ticket",
        cascade="all, delete-orphan",
        passive_deletes=True
    )

    events = relationship(
        "TicketEvent",
        back_populates="ticket",
        passive_deletes=True
    )
__table_args__ = (
    Index(
        "ix_tickets_customer_created",
        "customer_id",
        "created_at"
    ),
    Index(
        "ix_tickets_admin_queue",
        "status",
        "priority",
        "created_at"
    ),
    Index(
        "ix_tickets_assigned_status",
        "assigned_admin_id",
        "status",
        "created_at"
    ),
    Index(
        "ix_tickets_department_status",
        "department_id",
        "status",
        "created_at"
    ),
)