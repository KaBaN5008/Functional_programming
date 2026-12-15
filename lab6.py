from dataclasses import dataclass
from typing import Callable, Generic, Optional, TypeVar


T = TypeVar("T")
U = TypeVar("U")

ORDERS = (
    {"id": 1, "total": 1200, "status": "paid"},
    {"id": 2, "total": 850, "status": "pending"},
    {"id": 3, "total": 450, "status": "shipped"},
)


# Уровень 1
order_totals = lambda orders: map(lambda order: order["total"], orders)

TOTALS = lambda: list(order_totals(ORDERS))


# Уровень 2
@dataclass(frozen=True)
class OptionalBox(Generic[T]):
    value: Optional[T]

    def map(self, function: Callable[[T], U]) -> "OptionalBox[U]":
        return OptionalBox(
            function(self.value) if self.value is not None else None
        )


# Уровень 3
def find_order(orders, order_id: int) -> Optional[dict]:
    return OptionalBox(
        next(filter(lambda order: order["id"] == order_id, orders), None)
    ).map(dict).value


ORDER_BY_ID = lambda order_id: lambda: find_order(ORDERS, order_id)
