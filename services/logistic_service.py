from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models.shipment import ShipmentModel
from models.product import ProductModel
from schemas.shipment_schema import ShipmentCreate, ShipmentUpdateStatus

class LogisticService:
    @staticmethod
    def create_shipment(db: Session, shipment_data: ShipmentCreate):
        product = db.query(ProductModel).filter(ProductModel.id == shipment_data.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="المنتج غير موجود.")

        existing = db.query(ShipmentModel).filter(
            ShipmentModel.tracking_number == shipment_data.tracking_number
        ).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="رقم التتبع مسجل مسبقاً."
            )

        db_shipment = ShipmentModel(
            tracking_number=shipment_data.tracking_number,
            product_id=shipment_data.product_id,
            quantity=shipment_data.quantity,
            current_temp=shipment_data.current_temp,
            status="PENDING"
        )
        db.add(db_shipment)
        db.commit()
        db.refresh(db_shipment)
        return db_shipment

    @staticmethod
    def track_shipment(db: Session, tracking_number: str):
        shipment = db.query(ShipmentModel).filter(
            ShipmentModel.tracking_number == tracking_number
        ).first()
        if not shipment:
            raise HTTPException(status_code=404, detail="الشحنة غير موجودة.")
        return shipment

    @staticmethod
    def update_shipment_status(db: Session, tracking_number: str, update_data: ShipmentUpdateStatus):
        shipment = db.query(ShipmentModel).filter(
            ShipmentModel.tracking_number == tracking_number
        ).first()
        if not shipment:
            raise HTTPException(status_code=404, detail="الشحنة غير موجودة.")

        shipment.status = update_data.status
        if update_data.current_temp is not None:
            shipment.current_temp = update_data.current_temp
        db.commit()
        db.refresh(shipment)
        return shipment
