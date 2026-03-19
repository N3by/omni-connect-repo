from broker.integration_broker import IntegrationBroker
from broker.message_broker_client import MessageBrokerClient
from bridges.legacy_rest_system import LegacyRestSystem
from bridges.rest_bridge import RestBridge
from controllers.dispatch_controller import DispatchController
from controllers.tracking_controller import TrackingController
from mediator.dispatch_mediator import DispatchMediator
from services.fleet_service import FleetService
from services.insurance_service import InsuranceService
from services.inventory_service import InventoryService


class ApplicationContainer:
    """Shared composition root for the API and the Flask demo UI."""

    def __init__(self) -> None:
        message_broker_client = MessageBrokerClient()
        legacy_rest_system = LegacyRestSystem()
        rest_bridge = RestBridge(legacy_rest_system)
        integration_broker = IntegrationBroker(message_broker_client, rest_bridge)

        inventory_service = InventoryService()
        fleet_service = FleetService()
        insurance_service = InsuranceService()
        dispatch_mediator = DispatchMediator(
            inventory_service=inventory_service,
            fleet_service=fleet_service,
            insurance_service=insurance_service,
        )

        self.tracking_controller = TrackingController(integration_broker)
        self.dispatch_controller = DispatchController(dispatch_mediator)


def build_container() -> ApplicationContainer:
    return ApplicationContainer()
