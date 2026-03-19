from pydantic import BaseModel, Field


class DispatchResult(BaseModel):
    status: str = Field(..., min_length=1)
    message: str = Field(..., min_length=1)
