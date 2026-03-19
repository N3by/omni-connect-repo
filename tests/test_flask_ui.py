from flask_ui import build_flask_app


client = build_flask_app().test_client()


def test_tracking_page_renders_unified_shipment() -> None:
    response = client.get("/tracking?shipment_id=SHIP-001")

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "SHIP-001" in html
    assert "IN_TRANSIT" in html


def test_dispatch_page_renders_confirmed_dispatch() -> None:
    response = client.post(
        "/dispatch",
        data={
            "dispatch_id": "DSP-100",
            "shipment_id": "SHIP-001",
            "warehouse_id": "WH-BOG",
            "item_sku": "SKU-1",
            "item_quantity": "1",
        },
    )

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "CONFIRMADO" in html
    assert "DSP-100" in html
