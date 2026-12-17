from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_shipment_invalid_product():
    response = client.post(
        "/api/shipments/",
        json={
            "tracking_number": "TRK-ERR-1",
            "product_id": 99999,
            "quantity": 10
        }
    )
    assert response.status_code == 404

def test_track_nonexistent_shipment():
    response = client.get("/api/shipments/NO-SUCH-TRK")
    assert response.status_code == 404
