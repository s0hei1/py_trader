from apps.py_trader.data.config.settings import Settings
from fastapi import Depends
from apps.py_trader.data.db.db import get_db
from apps.py_trader.data.repository.broker_repo import BrokerRepo
from apps.py_trader.data.repository.candle_repo import CandleRepo
from apps.py_trader.data.repository.config_repo import ConfigRepo
from apps.py_trader.data.repository.flags_repo import FlagsRepo
from apps.py_trader.data.repository.pattern_repo import PatternRepo
from apps.py_trader.data.repository.place_order_request_doc_repo import PlaceOrderRequestDocRepo
from apps.py_trader.data.repository.strategy_repo import StrategyRepo
from apps.py_trader.data.repository.symbol_repo import SymbolRepo
from apps.py_trader.service.trading_service.trading_service import TradingService


class Container(object):

    @classmethod
    def settings(cls):
        return Settings()

    @classmethod
    def flags_repo(cls, db=Depends(get_db)) -> FlagsRepo:
        return FlagsRepo(db)

    @classmethod
    def configs_repo(cls, db = Depends(get_db)) -> ConfigRepo:
        return ConfigRepo(db)

    @classmethod
    def strategy_repo(cls, db = Depends(get_db)) -> StrategyRepo:
        return StrategyRepo(db)

    @classmethod
    def symbol_repo(cls, db = Depends(get_db)) -> SymbolRepo:
        return SymbolRepo(db)

    @classmethod
    def pattern_repo(cls, db = Depends(get_db)) -> PatternRepo:
        return PatternRepo(db)

    @classmethod
    def trading_service(cls, db = Depends(get_db)):
        return TradingService(db)

    @classmethod
    def place_order_request_doc_repo(cls, db = Depends(get_db)):
        return PlaceOrderRequestDocRepo(db)

    @classmethod
    def broker_repo(cls, db = Depends(get_db)):
        return BrokerRepo(db)

    @classmethod
    def candle_repo(cls, db = Depends(get_db)):
        return CandleRepo(db)


