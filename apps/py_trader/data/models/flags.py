from sqlalchemy.orm import Mapped, mapped_column
from apps.py_trader.data.models import Base

class Flags(Base):
    __tablename__ = 'flags'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=False)
    is_first_run: Mapped[bool] = mapped_column(default=False)
    is_development: Mapped[bool]
