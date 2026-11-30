from __future__ import annotations

from typing import Optional

from sqlalchemy import DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from apps.py_trader.data.enums.order_types_enum import OrderTypeEnum
from apps.py_trader.data.enums.place_order_status import PlaceOrderStatus
from apps.py_trader.data.enums.times_frame_enum import TimeFrameEnum
from apps.py_trader.data.models import Base, Strategy, Symbol, Pattern


class PlaceOrderRequestDoc(Base):
    __tablename__ = 'place_order_request_docs'
    id: Mapped[int] = mapped_column(primary_key=True)
    document_code : Mapped[int] = mapped_column(unique=True, index=True)
    creation_datetime: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    place_status : Mapped[PlaceOrderStatus]
    trading_platform : Mapped[str | None]

    entry_price : Mapped[float]
    stop_loss_price : Mapped[float]
    take_profit_price : Mapped[float]
    volume : Mapped[float]
    expected_commission : Mapped[float]
    risk_percentage : Mapped[float]

    order_type : Mapped[OrderTypeEnum]
    order_type_name : Mapped[str]

    symbol_id: Mapped[int] = mapped_column(ForeignKey('symbols.id'))
    symbol_name : Mapped[str]

    time_frame : Mapped[TimeFrameEnum]

    strategy_id : Mapped[int] = mapped_column(ForeignKey('strategies.id'))
    strategy_name : Mapped[str]

    pattern_id : Mapped[int | None] = mapped_column(ForeignKey('patterns.id'))

    is_locked : Mapped[bool] = mapped_column(default=False)

    strategy: Mapped['Strategy'] = relationship(back_populates="placed_order_requests")
    symbol: Mapped['Symbol'] = relationship()
    pattern : Mapped[Optional['Pattern']] = relationship()

