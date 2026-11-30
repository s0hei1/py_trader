from fastapi import APIRouter, Depends
from apps.py_trader.api.routing_helper.routes import Routes
from apps.py_trader.data.repository.broker_repo import BrokerRepo
from apps.py_trader.di import Container
from apps.py_trader.service.market_data.broker_schema import BrokerCreate, BrokerRead

broker_api_router = APIRouter(prefix=Routes.Broker.PREFIX, tags=["Brokers"])

@broker_api_router.post(Routes.Broker.CreateOne, response_model=BrokerRead)
async def create_broker(
    payload: BrokerCreate,
    broker_repo: BrokerRepo = Depends(Container.broker_repo)
):
    return await broker_repo.create_one(payload.to_broker())



@broker_api_router.get(Routes.Broker.ReadMany, response_model=list[BrokerRead])
async def list_brokers(
    broker_repo: BrokerRepo = Depends(Container.broker_repo)
):
    return await broker_repo.read_many()