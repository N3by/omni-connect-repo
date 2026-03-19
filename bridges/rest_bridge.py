from bridges.legacy_rest_system import LegacyRestSystem
from domain.shipment import Shipment


class RestBridge:
    """Adapter that isolates the internal domain from the legacy REST payload."""

    def __init__(self, legacy_rest_system: LegacyRestSystem) -> None:
        self._legacy_rest_system = legacy_rest_system

    def get_shipment_status(self, shipment_id: str) -> Shipment:
        tracking_payload = self._legacy_rest_system.get_tracking(shipment_id)
        return Shipment.model_validate(
            {
                "shipment_id": tracking_payload["trackingNumber"],
                "status": tracking_payload["currentState"],
                "origin": tracking_payload["sourceHub"],
                "destination": tracking_payload["targetHub"],
                "eta": tracking_payload["estimatedDelivery"],
            }
        )
