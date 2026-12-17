from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_register_product():
    response = client.post(
        "/api/inventory/products",
        headers={"x-role": "admin"},
        json={
            "sku": "MILK-001",
            "name": "حليب طازج",
            "category": "ألبان",
            "quantity": 50,
            "max_temperature": 4.0,
            "expiry_date": "2027-01-01T00:00:00"
        }
    )
    assert response.status_code in [200, 400]

def test_audit_temperature_alert():
    response = client.get("/api/inventory/products/1/audit?current_temp=10.0")
    assert response.status_code == 200
    assert response.json()["status"] == "ALERT"

def test_audit_invalid_product():
    response = client.get("/api/inventory/products/99999/audit?current_temp=2.0")
    assert response.status_code == 404

def test_spoilage_report():
    response = client.get("/api/inventory/reports/spoilage")
    assert response.status_code == 200
    assert "total_expired" in response.json()
