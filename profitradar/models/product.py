from profitradar.validators import non_negative_number

class Product:
    def __init__(self, name, buy_price, sell_price, stock):
        self.name = name
        self.buy_price = buy_price
        self.sell_price = sell_price
        self.stock = stock

    @property
    def name(self):
            return self.name

    @name.setter
    def name(self, value):
            value = str(value).strip()
            if not value:
                raise ValueError("Name cannot be empty")
            self.name = value

    @property
    def buy_price(self):
            return self.buy_price

    @buy_price.setter
    def buy_price(self, value):
            self.buy_price = non_negative_number(value, "Buying price")

    @property
    def sell_price(self):
            return self.sell_price

    @sell_price.setter
    def sell_price(self, value):
            self.sell_price = non_negative_number(value, "Selling price")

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