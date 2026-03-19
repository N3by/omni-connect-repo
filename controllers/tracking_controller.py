from fastapi import HTTPException

from broker.integration_broker import IntegrationBroker
from domain.shipment import Shipment


class TrackingController:
    def __init__(self, integration_broker: IntegrationBroker) -> None:
        self._integration_broker = integration_broker

    def consult_shipment(self, shipment_id: str) -> Shipment:
        try:
            return self._integration_broker.request_tracking(shipment_id)
        except KeyError as error:
            raise HTTPException(status_code=404, detail=str(error)) from error
