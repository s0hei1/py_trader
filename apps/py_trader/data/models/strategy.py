from typing import List

from sqlalchemy.orm import Mapped, mapped_column, relationship
from apps.py_trader.data.enums.strategy_type import StrategyType
from apps.py_trader.data.models import Base


class Strategy(Base):
    __tablename__ = 'strategies'

    id: Mapped[int] = mapped_column(primary_key=True)
    strategy_name: Mapped[str]
    strategy_type: Mapped[StrategyType]

    placed_order_requests: Mapped[List['PlaceOrderRequestDoc']] = relationship(back_populates="strategy")
