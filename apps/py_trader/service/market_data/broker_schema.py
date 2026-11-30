from pydantic import BaseModel, ConfigDict, model_validator,Field

from apps.py_trader.data.models import Broker


class BrokerCreate(BaseModel):
    name: str

    def to_broker(self) -> Broker:
        return Broker(
            name = self.name,
        )

class BrokerRead(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)
