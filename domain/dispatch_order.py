from pydantic import BaseModel, Field


class DispatchItem(BaseModel):
    sku: str = Field(..., min_length=1)
    quantity: int = Field(..., gt=0)


class DispatchOrder(BaseModel):
    dispatch_id: str = Field(..., min_length=1)
    shipment_id: str = Field(..., min_length=1)
    warehouse_id: str = Field(..., min_length=1)
    items: list[DispatchItem] = Field(..., min_length=1)
