from profitradar.validators import non_negative_number

class Product:
    def __init__(self, name, buy_price, sell_price, stock):
        self.name = name
        self.buy_price = buy_price
        self.sell_price = sell_price
        self.stock = stock
        self._sale_items = []

    @property
    def name(self):
            return self._name

    @name.setter
    def name(self, value):
            value = str(value).strip()
            if not value:
                raise ValueError("Name cannot be empty")
            self._name = value

    @property
    def buy_price(self):
            return self._buy_price

    @buy_price.setter
    def buy_price(self, value):
            self._buy_price = non_negative_number(value, "Buying price")

    @property
    def sell_price(self):
            return self._sell_price

    @sell_price.setter
    def sell_price(self, value):
            self._sell_price = non_negative_number(value, "Selling price")

    @property
    def stock(self):
            return self._stock

    @stock.setter
    def stock(self, value):
            number = non_negative_number(value, "Stock")
            if number != int(number):
                raise ValueError("Stock must be an whole number")
            self._stock = int(number)

    def reduce_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1")
        if quantity > self.stock:
            raise ValueError(f"Only {self._stock} of {self.name} in stock")
        self.stock = self._stock - quantity

    def restock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1")
        self.stock = self._stock + quantity

    @property
    def profit_per_unit(self):
        return self._sell_price - self._buy_price

    @property
    def margin(self):
        if self._sell_price == 0:
            return 0.0
        return (self.profit_per_unit / self._sell_price) * 100

    def __str__(self):
        return f"{self._name} | buy {self._buy_price:g} | " f"sell {self._sell_price:g} | stock {self._stock}"

        @property
    def sale_items(self):
        """Every SaleItem that includes this product (a copy of the list)."""
        return list(self._sale_items)

    @property
    def sales(self):
        """Every Sale this product appears in (many-to-many)."""
        return [item.sale for item in self._sale_items]

    def link_sale_item(self, item):
        """Called by Sale when an item for this product is added."""
        self._sale_items.append(item)

    def to_dict(self):
        """Turn the product into a JSON-friendly dictionary."""
        return {
            "name": self._name,
            "buy_price": self._buy_price,
            "sell_price": self._sell_price,
            "stock": self._stock,
        }