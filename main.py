from profitradar.models.expense import Expense
from profitradar.models.product import Product
from profitradar.models.sale import Sale
from profitradar.models.shop import Shop

shop = Shop("Njeri's Duka")
sugar = Product("Sugar 1kg", 150, 190, 60)
milk = Product("Milk 500ml", 50, 60, 30)
shop.add_product(sugar)
shop.add_product(milk)

sale = Sale("2026-12-15")
sale.add_item(sugar, 5)
sale.add_item(milk, 10)
shop.record_sale(sale)

print(sale)
print("Items:", [(i.product.name, i.quantity) for i in sale.items])
print("Sugar sales:", len(sugar.sales), "| Sale products:", [p.name for p in sale.products])
print("Stock now:", sugar.stock, milk.stock)
print("Profit:", sale.profit)

try:
    Sale().add_item(sugar, 999)
except ValueError as error:
    print("Caught:", error)

shop.add_expense(Expense("Transport", 600, "2026-12-15", "Delivery"))
print(shop.expenses[0])