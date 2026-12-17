from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.product_schema import ProductCreate, ProductResponse
from services.inventory_service import InventoryService
from services.auth_service import AuthService

router = APIRouter()

@router.post("/products", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    x_role: str = Header(default="admin"),
    db: Session = Depends(get_db)
):
    AuthService.check_role(x_role, ["admin", "manager"])
    return InventoryService.register_product(db, product)

@router.get("/products/{product_id}/audit")
def audit_product(product_id: int, current_temp: float, db: Session = Depends(get_db)):
    return InventoryService.audit_storage_conditions(db, product_id, current_temp)

@router.get("/reports/spoilage")
def spoilage_report(db: Session = Depends(get_db)):
    return InventoryService.get_spoilage_report(db)
