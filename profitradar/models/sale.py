from profitradar.models.sale_item import SaleItem
from profitradar.models.transaction import Transaction


class Sale(Transaction):
    """A customer purchase. One sale has many items (one-to-many)."""

    def __init__(self, transaction_date=None):
        super().__init__(transaction_date)
        self._items = []

    @property
    def items(self):
        return list(self._items)

    @property
    def products(self):
        return [item.product for item in self._items]

    @property
    def amount(self):
        return sum(item.total for item in self._items)

    @property
    def cost(self):
        return sum(item.cost for item in self._items)

    @property
    def profit(self):
        return self.amount - self.cost

    def link_item(self, item):
        """Attach an existing SaleItem. Used when loading; does not touch stock."""
        item.sale = self
        self._items.append(item)
        item.product.link_sale_item(item)

    def add_item(self, product, quantity):
        """Record a sale of `quantity` units of `product` and reduce its stock."""
        item = SaleItem(product, quantity)
        product.reduce_stock(item.quantity)
        self.link_item(item)
        return item

    def describe(self):
        names = ", ".join(f"{i.product.name} x{i.quantity}" for i in self._items)
        return f"{super().describe()} | {names}"

    def to_dict(self):
        return {
            "date": self.date.isoformat(),
            "items": [item.to_dict() for item in self._items],
        }