from datetime import datetime
from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from apps.py_trader.data.models import Base


class Config(Base):
    __tablename__ = 'configs'
    id: Mapped[int] = mapped_column(primary_key=True)
    creation_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    maximum_risk_percentage: Mapped[float] = mapped_column(default=1.0)
    default_risk_percentage: Mapped[float] = mapped_column(default=1.0)
    total_balance: Mapped[float] = mapped_column(default=0.0)
