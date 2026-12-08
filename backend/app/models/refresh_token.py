
import uuid
from datetime import datetime
from uuid import UUID

from sqlalchemy import (
    String, ForeignKey, DateTime, Index,
    UniqueConstraint, Uuid, func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.database.base import Base, UUIDMixin, TimestampMixin


class RefreshToken(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "refresh_tokens"

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False
    )

    token_hash: Mapped[str] = mapped_column(
        String(128), nullable=False
    )

    token_family_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        default=uuid.uuid4,
        nullable=False
    )

    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    revoked_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    replaced_by_token_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("refresh_tokens.id", ondelete="SET NULL"),
        nullable=True
    )

    user = relationship(
        "User",
        back_populates="refresh_tokens"
    )

    replaced_by = relationship(
        "RefreshToken",
        remote_side="RefreshToken.id",
        uselist=False
    )

    __table_args__ = (
        UniqueConstraint(
            "token_hash",
            name="uq_refresh_tokens_hash"
        ),
        Index(
            "ix_refresh_tokens_user",
            "user_id"
        ),
        Index(
            "ix_refresh_tokens_expiry",
            "expires_at"
        ),
        Index(
            "ix_refresh_tokens_family",
            "token_family_id"
        ),
    )
