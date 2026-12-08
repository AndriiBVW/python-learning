# Тиждень 3: класи, dataclass (твоя фінальна версія з чату, без змін)

from dataclasses import dataclass


@dataclass
class CartItem:
    name: str
    price: float
    qty: int


class Cart:
    def __init__(self) -> None:
        self.items: dict[str, CartItem] = {}

    def add(self, name: str, price: float, qty: int = 1) -> None:
        old_qty = self.items[name].qty if name in self.items else 0
        self.items[name] = CartItem(name, price, old_qty + qty)

    def remove(self, name: str) -> None:
        del self.items[name]

    def total(self) -> float:
        total = 0.0
        for item in self.items.values():
            total += item.qty * item.price
        return total

    def count(self) -> int:
        return sum(item.qty for item in self.items.values())


if __name__ == "__main__":
    cart = Cart()
    cart.add("apple", 10.0, 3)
    cart.add("bread", 25.0)
    cart.add("apple", 10.0, 2)
    assert cart.count() == 6
    assert cart.total() == 75.0
    cart.remove("bread")
    assert cart.total() == 50.0
    assert cart.count() == 5
    assert Cart().total() == 0

    print("✅ Тиждень 3: Cart працює")
