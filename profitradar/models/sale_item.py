from profitradar.validators import non_negative_number, positive_number


class SaleItem:
    def __init__(self, product, quantity, sell_price=None, buy_price=None):
        self._product = product
        self._sale = None
        self.quantity = quantity
        if sell_price is None:
            self._sell_price = product.sell_price
        else:
            self._sell_price = non_negative_number(sell_price, "Selling price")
        if buy_price is None:
            self._buy_price = product.buy_price
        else:
            self._buy_price = non_negative_number(buy_price, "Buying price")

    @property
    def product(self):
        return self._product

    @property
    def sale(self):
        return self._sale

    @sale.setter
    def sale(self, value):
        self._sale = value

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        number = positive_number(value, "Quantity")
        if number != int(number):
            raise ValueError("Quantity must be a whole number")
        self._quantity = int(number)

    @property
    def sell_price(self):
        return self._sell_price

    @property
    def buy_price(self):
        return self._buy_price

    @property
    def total(self):
        return self._quantity * self._sell_price

    @property
    def cost(self):
        return self._quantity * self._buy_price

    @property
    def profit(self):
        return self.total - self.cost

    def to_dict(self):
        return {
            "product": self._product.name,
            "quantity": self._quantity,
            "sell_price": self._sell_price,
            "buy_price": self._buy_price,
        }