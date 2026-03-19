from domain.dispatch_order import DispatchOrder


class FleetService:
    def assign_truck(self, order: DispatchOrder) -> bool:
        return order.warehouse_id != "NO-FLEET"
