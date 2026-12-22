from typing import TypedDict

class InventoryState(TypedDict,total="false"):
    question: str
    intent: str
    product_name: str
    requested_qty: int | None
    available_qty: int | None
    unit_price: float | None
    response: str