from domain.dispatch_order import DispatchOrder
from domain.dispatch_result import DispatchResult
from services.fleet_service import FleetService
from services.insurance_service import InsuranceService
from services.inventory_service import InventoryService


class DispatchMediator:
    """Centralizes dispatch coordination so services stay decoupled."""

    def __init__(
        self,
        inventory_service: InventoryService,
        fleet_service: FleetService,
        insurance_service: InsuranceService,
    ) -> None:
        self._inventory_service = inventory_service
        self._fleet_service = fleet_service
        self._insurance_service = insurance_service

    def plan_and_dispatch(self, order: DispatchOrder) -> DispatchResult:
        if not self._inventory_service.check_availability(order.items):
            return DispatchResult(
                status="RECHAZADO",
                message="La validacion de inventario fallo para al menos uno de los items solicitados.",
            )

        if not self._fleet_service.assign_truck(order):
            return DispatchResult(
                status="RECHAZADO",
                message="No hay capacidad de flota disponible para la bodega seleccionada.",
            )

        if not self._insurance_service.validate(order):
            return DispatchResult(
                status="RECHAZADO",
                message="La validacion de seguro fallo para el envio.",
            )

        return DispatchResult(
            status="CONFIRMADO",
            message=f"El despacho {order.dispatch_id} fue confirmado correctamente.",
        )
