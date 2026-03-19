from typing import Any


class LegacyRestSystem:
    """Mock gateway representing the acquired company's REST API."""

    def __init__(self) -> None:
        self._shipments: dict[str, dict[str, Any]] = {
            "SHIP-001": {
                "trackingNumber": "SHIP-001",
                "currentState": "IN_TRANSIT",
                "sourceHub": "Bogota DC",
                "targetHub": "Medellin Hub",
                "estimatedDelivery": "2026-03-15",
            },
            "SHIP-002": {
                "trackingNumber": "SHIP-002",
                "currentState": "DELIVERED",
                "sourceHub": "Cali DC",
                "targetHub": "Barranquilla Hub",
                "estimatedDelivery": "2026-03-11",
            },
        }

    def get_tracking(self, shipment_id: str) -> dict[str, Any]:
        if shipment_id not in self._shipments:
            raise KeyError(f"El envio '{shipment_id}' no fue encontrado en el sistema legacy REST.")
        return self._shipments[shipment_id].copy()
