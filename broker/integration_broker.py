from typing import Any

from bridges.rest_bridge import RestBridge
from domain.shipment import Shipment

from .message_broker_client import MessageBrokerClient


class IntegrationBroker:
    """Coordinates tracking requests between the app layer, messaging, and bridges."""

    def __init__(
        self,
        message_broker_client: MessageBrokerClient,
        rest_bridge: RestBridge,
    ) -> None:
        self._message_broker_client = message_broker_client
        self._rest_bridge = rest_bridge

    def request_tracking(self, shipment_id: str) -> Shipment:
        self.publish({"event": "tracking_requested", "shipment_id": shipment_id})

        cached = self._message_broker_client.get_read_model(shipment_id)
        if cached is not None:
            return Shipment.model_validate(cached)

        shipment = self._rest_bridge.get_shipment_status(shipment_id)
        self._message_broker_client.publish(
            "tracking.responses",
            shipment.model_dump(mode="json"),
        )
        return shipment

    def publish(self, message: dict[str, Any]) -> None:
        self._message_broker_client.publish("tracking.requests", message)
