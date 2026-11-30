from sqlalchemy import ForeignKey, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from apps.py_trader.data.enums.times_frame_enum import TimeFrameEnum
from apps.py_trader.data.models import Base
from datetime import datetime
from apps.py_trader.data.models import Symbol

class Broker(Base):
    __tablename__ = 'brokers'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(32))


class Candle(Base):
    __tablename__ = 'candles'
    id: Mapped[int] = mapped_column(primary_key=True)
    symbol_id : Mapped[int] = mapped_column(ForeignKey('symbols.id'),index = True)
    broker_id : Mapped[int] = mapped_column(ForeignKey('brokers.id'), index = True)
    date_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    open_ : Mapped[float]
    high : Mapped[float]
    low : Mapped[float]
    close : Mapped[float]
    volume : Mapped[float]
    time_frame_id : Mapped[TimeFrameEnum]

    symbol : Mapped[Symbol] = relationship()
    broker : Mapped[Broker] = relationship()
