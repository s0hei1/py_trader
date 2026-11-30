from __future__ import annotations
from datetime import datetime
from sqlalchemy import ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from apps.py_trader.data.enums.times_frame_enum import TimeFrameEnum
from apps.py_trader.data.models import Base
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from apps.py_trader.data.models import Symbol


class PatternGroup(Base):
    __tablename__ = 'pattern_groups'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(unique=True)
    is_active: Mapped[bool] = mapped_column(default=True)

    patterns: Mapped[List[Pattern]] = relationship(back_populates="pattern_group")


class Pattern(Base):
    __tablename__ = 'patterns'
    id: Mapped[int] = mapped_column(primary_key=True)
    pattern_group_id: Mapped[int] = mapped_column(ForeignKey('pattern_groups.id'))
    pattern_first_candle: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    pattern_last_candle: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    is_active: Mapped[bool] = mapped_column(default=True)
    time_frame: Mapped[TimeFrameEnum]
    symbol_id: Mapped[int] = mapped_column(ForeignKey('symbols.id'))

    symbol: Mapped['Symbol'] = relationship()
    pattern_group: Mapped[PatternGroup] = relationship(back_populates="patterns")
