from dataclasses import dataclass


@dataclass(frozen=True)
class CallRoute:
    url : str
    method : str

class APIRoute:
    path : str
