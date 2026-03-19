from fastapi.testclient import TestClient

from main import build_app


client = TestClient(build_app())


def test_get_tracking_returns_unified_shipment() -> None:
    response = client.get("/tracking/SHIP-001")

    assert response.status_code == 200
    payload = response.json()
    assert payload["shipment_id"] == "SHIP-001"
    assert payload["status"] == "IN_TRANSIT"


def test_post_dispatch_returns_confirmed_result() -> None:
    response = client.post(
        "/dispatch",
        json={
            "dispatch_id": "DSP-001",
            "shipment_id": "SHIP-001",
            "warehouse_id": "WH-BOG",
            "items": [{"sku": "SKU-1", "quantity": 1}],
        },
    )

    assert response.status_code == 200
    assert response.json()["status"] == "CONFIRMADO"


def test_post_dispatch_returns_rejected_result() -> None:
    response = client.post(
        "/dispatch",
        json={
            "dispatch_id": "DSP-002",
            "shipment_id": "UNINSURED-001",
            "warehouse_id": "WH-BOG",
            "items": [{"sku": "SKU-1", "quantity": 1}],
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "RECHAZADO"
    assert "seguro" in payload["message"].lower()
