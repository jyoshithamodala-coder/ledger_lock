from pydantic import BaseModel, Field, ConfigDict
from typing import Literal
class EventIn(BaseModel):
    model_config=ConfigDict(extra="forbid")
    event_type: Literal["ACCESS_GRANTED","ACCESS_DENIED","RECORD_CREATED","RECORD_VERIFIED"]
    actor_id: str=Field(pattern=r"^synthetic-[a-z0-9-]{1,32}$")
    resource_id: str=Field(pattern=r"^resource-[a-z0-9-]{1,32}$")
    action: Literal["read","create","verify"]
    outcome: Literal["success","failure","denied"]
