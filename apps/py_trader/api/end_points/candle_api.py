from fastapi import APIRouter, Depends, UploadFile, HTTPException

from apps.py_trader.api.routing_helper.routes import Routes
from apps.py_trader.data.enums.times_frame_enum import TimeFrameEnum
from apps.py_trader.data.repository.candle_repo import CandleRepo
from apps.py_trader.di import Container
from logging import getLogger
import datetime as dt
from apps.py_trader.service.market_data.candle_schema import CandleRead, CandleCreate, candle_create_to_candle, \
    validate_candles_csv_file

logger = getLogger(__name__)
candle_api_router = APIRouter(prefix=Routes.Candle.PREFIX, tags=["Candles"])

@candle_api_router.post(Routes.Candle.CreateMany, response_model=list[CandleRead])
async def create_many_candles(
    payloads: list[CandleCreate],
    candle_repo: CandleRepo = Depends(Container.candle_repo)
):
    logger.info(len(payloads))

    return await candle_repo.create_many(
        candle_create_to_candle(payloads)
    )

@candle_api_router.get(Routes.Candle.ReadMany, response_model=list[CandleRead])
async def read_many_candles(
    broker_id : int,
    symbol_id : int,
    time_frame_id : TimeFrameEnum,
    from_datetime : dt.datetime | None = None,
    to_datetime : dt.datetime | None = None,
    candle_repo: CandleRepo = Depends(Container.candle_repo)
):

    return await candle_repo.read_many(
        broker_id = broker_id,
        symbol_id = symbol_id,
        time_frame_id = time_frame_id,
        from_date_time=from_datetime,
        to_date_time=to_datetime,
    )

@candle_api_router.post(Routes.Candle.CreateManyByFile, response_model=CandleRead)
async def create_many_candles_by_file(
    file: UploadFile,
    candle_repo: CandleRepo = Depends(Container.candle_repo)
):
    file = validate_candles_csv_file(file)





