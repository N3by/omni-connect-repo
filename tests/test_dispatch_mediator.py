from domain.dispatch_order import DispatchItem, DispatchOrder
from mediator.dispatch_mediator import DispatchMediator
from services.fleet_service import FleetService
from services.insurance_service import InsuranceService
from services.inventory_service import InventoryService


def build_order(**overrides: str) -> DispatchOrder:
    payload = {
        "dispatch_id": "DSP-001",
        "shipment_id": "SHIP-001",
        "warehouse_id": "WH-BOG",
        "items": [DispatchItem(sku="SKU-1", quantity=1)],
    }
    payload.update(overrides)
    return DispatchOrder(**payload)


def test_dispatch_mediator_returns_confirmed_when_all_services_pass() -> None:
    mediator = DispatchMediator(InventoryService(), FleetService(), InsuranceService())

    result = mediator.plan_and_dispatch(build_order())

    assert result.status == "CONFIRMADO"


def test_dispatch_mediator_returns_rejected_when_inventory_fails() -> None:
    mediator = DispatchMediator(InventoryService(), FleetService(), InsuranceService())

    result = mediator.plan_and_dispatch(
        build_order(items=[DispatchItem(sku="OUT-OF-STOCK", quantity=1)])
    )

    assert result.status == "RECHAZADO"
    assert "inventario" in result.message.lower()
