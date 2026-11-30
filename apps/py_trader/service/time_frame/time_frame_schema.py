from pydantic import BaseModel,ConfigDict


class TimeFrameRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    # id: int
    name: str
    # resolution: int
