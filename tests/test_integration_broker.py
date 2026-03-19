from bridges.legacy_rest_system import LegacyRestSystem
from bridges.rest_bridge import RestBridge
from broker.integration_broker import IntegrationBroker
from broker.message_broker_client import MessageBrokerClient


def test_rest_bridge_transforms_legacy_payload() -> None:
    bridge = RestBridge(LegacyRestSystem())

    shipment = bridge.get_shipment_status("SHIP-001")

    assert shipment.shipment_id == "SHIP-001"
    assert shipment.status == "IN_TRANSIT"
    assert shipment.origin == "Bogota DC"


def test_integration_broker_publishes_and_delegates_to_rest_bridge() -> None:
    message_broker = MessageBrokerClient()
    broker = IntegrationBroker(message_broker, RestBridge(LegacyRestSystem()))

    shipment = broker.request_tracking("SHIP-001")

    requests = message_broker.consume("tracking.requests")
    responses = message_broker.consume("tracking.responses")

    assert shipment.shipment_id == "SHIP-001"
    assert requests[-1]["shipment_id"] == "SHIP-001"
    assert responses[-1]["shipment_id"] == "SHIP-001"
