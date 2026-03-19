from fastapi import FastAPI

from app_factory import build_container
from domain.dispatch_order import DispatchOrder
from domain.dispatch_result import DispatchResult
from domain.shipment import Shipment


def build_app() -> FastAPI:
    container = build_container()

    app = FastAPI(
        title="Omni Logistic Connect",
        description="MVP platform for unified shipment tracking and dispatch orchestration.",
        version="0.1.0",
    )

    @app.get("/tracking/{shipment_id}", response_model=Shipment, tags=["tracking"])
    def get_tracking(shipment_id: str) -> Shipment:
        return container.tracking_controller.consult_shipment(shipment_id)

    @app.post("/dispatch", response_model=DispatchResult, tags=["dispatch"])
    def create_dispatch(order: DispatchOrder) -> DispatchResult:
        return container.dispatch_controller.create_dispatch(order)

    return app


app = build_app()
