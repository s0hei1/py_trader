from fastapi import APIRouter, Depends

from apps.py_trader.api.routing_helper.routes import Routes
from apps.py_trader.data.enums.times_frame_enum import TimeFrameEnum
from apps.py_trader.service.time_frame.time_frame_schema import TimeFrameRead

timeframe_api_router = APIRouter(prefix=Routes.TimeFrame.PREFIX, tags=["TimeFrames"])

@timeframe_api_router.get(Routes.TimeFrame.ReadMany, response_model=list[TimeFrameRead])
async def read_many_timeframes():
    return [TimeFrameRead(name = i.value) for i in TimeFrameEnum]
