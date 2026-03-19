from collections import defaultdict
from copy import deepcopy
from typing import Any


class MessageBrokerClient:
    """In-memory broker and read store used to demonstrate pub/sub decoupling."""

    def __init__(self) -> None:
        self._topics: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self._read_store: dict[str, dict[str, Any]] = {}

    def publish(self, topic: str, message: dict[str, Any]) -> None:
        stored_message = deepcopy(message)
        self._topics[topic].append(stored_message)

        shipment_id = stored_message.get("shipment_id")
        if topic == "tracking.responses" and shipment_id:
            self._read_store[shipment_id] = stored_message

    def consume(self, topic: str) -> list[dict[str, Any]]:
        return deepcopy(self._topics.get(topic, []))

    def get_read_model(self, shipment_id: str) -> dict[str, Any] | None:
        cached_message = self._read_store.get(shipment_id)
        return deepcopy(cached_message) if cached_message else None
