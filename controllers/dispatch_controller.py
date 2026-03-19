from domain.dispatch_order import DispatchOrder
from domain.dispatch_result import DispatchResult
from mediator.dispatch_mediator import DispatchMediator


class DispatchController:
    def __init__(self, dispatch_mediator: DispatchMediator) -> None:
        self._dispatch_mediator = dispatch_mediator

    def create_dispatch(self, order: DispatchOrder) -> DispatchResult:
        return self._dispatch_mediator.plan_and_dispatch(order)
