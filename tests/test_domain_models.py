from datetime import date

from domain.dispatch_order import DispatchItem, DispatchOrder
from domain.dispatch_result import DispatchResult
from domain.shipment import Shipment


def test_shipment_model_validation() -> None:
    shipment = Shipment(
        shipment_id="SHIP-001",
        status="IN_TRANSIT",
        origin="Bogota DC",
        destination="Medellin Hub",
        eta=date(2026, 3, 15),
    )

    assert shipment.shipment_id == "SHIP-001"
    assert shipment.eta == date(2026, 3, 15)


def test_dispatch_order_model_validation() -> None:
    order = DispatchOrder(
        dispatch_id="DSP-001",
        shipment_id="SHIP-001",
        warehouse_id="WH-BOG",
        items=[DispatchItem(sku="SKU-1", quantity=2)],
    )

    assert order.items[0].sku == "SKU-1"


def test_dispatch_result_model_validation() -> None:
    result = DispatchResult(status="CONFIRMADO", message="Despacho creado.")

    assert result.status == "CONFIRMADO"
