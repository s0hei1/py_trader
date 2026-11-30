from sqlalchemy.orm import Mapped, mapped_column
from apps.py_trader.data.models import Base
from third_party.candlestic import symbol


class Symbol(Base):
    __tablename__ = 'symbols'
    id: Mapped[int] = mapped_column(primary_key=True)
    base_currency: Mapped[str]
    quote_currency: Mapped[str]
    decimal_places: Mapped[int | None]
    prefix: Mapped[str | None]
    suffix: Mapped[str | None]

    def to_thirdparty_symbol(self) -> symbol.Symbol:
        return symbol.Symbol(
            self.id,
            self.base_currency,
            self.quote_currency,
            self.decimal_places,
            prefix= self.prefix if self.prefix is not None else '',
            suffix=self.suffix if self.suffix is not None else '',
        )

    def __str__(self):
        return f'{self.base_currency}{self.quote_currency}'
