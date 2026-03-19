from datetime import date

from pydantic import BaseModel, Field


class Shipment(BaseModel):
    shipment_id: str = Field(..., min_length=1)
    status: str = Field(..., min_length=1)
    origin: str = Field(..., min_length=1)
    destination: str = Field(..., min_length=1)
    eta: date
