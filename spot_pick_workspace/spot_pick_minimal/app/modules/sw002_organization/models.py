import uuid
from datetime import datetime
from sqlalchemy import String, ForeignKey, DateTime, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from spot_pick_minimal.app.database import Base

class TradeCenter(Base):
    __tablename__ = "trade_centers"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    trade_center_code: Mapped[str] = mapped_column(String(4), unique=True, index=True, nullable=False)
    business_name: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="ACTIVE")

class UserTradeCenterMapping(Base):
    __tablename__ = "user_trade_center_mappings"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    trade_center_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("trade_centers.id"), nullable=False)
    mapping_type: Mapped[str] = mapped_column(String(20), default="PRIMARY")
    valid_until: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=True)
    __table_args__ = (UniqueConstraint("user_id", "trade_center_id", "mapping_type", name="uix_user_tc_mapping"),)
