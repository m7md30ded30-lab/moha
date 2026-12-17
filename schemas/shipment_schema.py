from pydantic import BaseModel
from typing import Optional
import datetime

class ShipmentCreate(BaseModel):
    tracking_number: str
    product_id: int
    quantity: int
    current_temp: Optional[float] = None

class ShipmentUpdateStatus(BaseModel):
    status: str
    current_temp: Optional[float] = None

class ShipmentResponse(ShipmentCreate):
    id: int
    status: str
    created_at: datetime.datetime

    class Config:
        from_attributes = True
