from domain.dispatch_order import DispatchItem


class InventoryService:
    def check_availability(self, items: list[DispatchItem]) -> bool:
        return all(item.quantity > 0 and item.sku != "OUT-OF-STOCK" for item in items)
