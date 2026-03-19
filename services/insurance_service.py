from domain.dispatch_order import DispatchOrder


class InsuranceService:
    def validate(self, order: DispatchOrder) -> bool:
        return not order.shipment_id.startswith("UNINSURED")
