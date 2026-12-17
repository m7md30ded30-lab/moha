from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.shipment_schema import ShipmentCreate, ShipmentUpdateStatus, ShipmentResponse
from services.logistic_service import LogisticService

router = APIRouter()

@router.post("/", response_model=ShipmentResponse)
def create_shipment(shipment: ShipmentCreate, db: Session = Depends(get_db)):
    return LogisticService.create_shipment(db, shipment)

@router.get("/{tracking_number}", response_model=ShipmentResponse)
def track_shipment(tracking_number: str, db: Session = Depends(get_db)):
    return LogisticService.track_shipment(db, tracking_number)

@router.patch("/{tracking_number}", response_model=ShipmentResponse)
def update_status(tracking_number: str, data: ShipmentUpdateStatus, db: Session = Depends(get_db)):
    return LogisticService.update_shipment_status(db, tracking_number, data)
