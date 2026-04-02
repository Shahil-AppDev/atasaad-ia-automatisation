from sqlalchemy import String, Enum, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
import enum
from app.models.base import TimestampMixin
from app.db.session import Base


class AutomationStatus(str, enum.Enum):
    active = "active"
    paused = "paused"
    error = "error"


class TriggerType(str, enum.Enum):
    schedule = "schedule"
    webhook = "webhook"
    manual = "manual"


class Automation(Base, TimestampMixin):
    __tablename__ = "automations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    n8n_workflow_id: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[AutomationStatus] = mapped_column(Enum(AutomationStatus), default=AutomationStatus.active)
    trigger_type: Mapped[TriggerType] = mapped_column(Enum(TriggerType), default=TriggerType.manual)
    last_run_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    next_run_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    user: Mapped["User"] = relationship(back_populates="automations")
