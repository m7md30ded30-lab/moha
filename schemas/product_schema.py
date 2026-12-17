from pydantic import BaseModel
import datetime

class ProductCreate(BaseModel):
    sku: str
    name: str
    category: str
    quantity: int = 0
    max_temperature: float
    expiry_date: datetime.datetime

class ProductResponse(ProductCreate):
    id: int
    created_at: datetime.datetime

    class Config:
        from_attributes = True
