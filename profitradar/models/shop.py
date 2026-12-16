from profitradar.models.expense import Expense
from profitradar.models.product import Product
from profitradar.models.sale import Sale
from profitradar.models.sale_item import SaleItem


class Shop:
    """The shop owns many products, many sales and many expenses (one-to-many)."""

    def __init__(self, name="My Shop"):
        self.name = name
        self._products = []
        self._sales = []
        self._expenses = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = str(value).strip()
        if not value:
            raise ValueError("Shop name cannot be empty")
        self._name = value

    @property
    def products(self):
        return list(self._products)

    @property
    def sales(self):
        return list(self._sales)

    @property
    def expenses(self):
        return list(self._expenses)

    def find_product(self, name):
        wanted = str(name).strip().lower()
        for product in self._products:
            if product.name.lower() == wanted:
                return product
        return None

    def add_product(self, product):
        if self.find_product(product.name):
            raise ValueError(f"A product called {product.name} already exists")
        self._products.append(product)

    def remove_product(self, product):
        if product.sale_items:
            raise ValueError("This product has sales, so it cannot be deleted")
        self._products.remove(product)

    def record_sale(self, sale):
        if not sale.items:
            raise ValueError("A sale needs at least one item")
        self._sales.append(sale)

    def add_expense(self, expense):
        self._expenses.append(expense)

    def to_dict(self):
        return {
            "name": self._name,
            "products": [product.to_dict() for product in self._products],
            "sales": [sale.to_dict() for sale in self._sales],
            "expenses": [expense.to_dict() for expense in self._expenses],
        }

    @classmethod
    def from_dict(cls, data):
        """Rebuild a Shop, and all its relationships, from saved data."""
        shop = cls(data.get("name", "My Shop"))
        for row in data.get("products", []):
            shop.add_product(
                Product(row["name"], row["buy_price"], row["sell_price"], row["stock"])
            )
        for row in data.get("sales", []):
            sale = Sale(row["date"])
            for item_row in row["items"]:
                product = shop.find_product(item_row["product"])
                if product is None:
                    raise ValueError(
                        f"Saved sale refers to an unknown product: {item_row['product']}"
                    )
                sale.link_item(
                    SaleItem(
                        product,
                        item_row["quantity"],
                        item_row["sell_price"],
                        item_row["buy_price"],
                    )
                )
            shop.record_sale(sale)
        for row in data.get("expenses", []):
            shop.add_expense(
                Expense(row["category"], row["amount"], row["date"], row.get("note", ""))
            )
        return shop