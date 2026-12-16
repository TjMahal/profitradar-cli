from profitradar.models.expense import Expense
from profitradar.models.product import Product

sugar = Product("Sugar 1kg", 150, 190, 60)
print(sugar)
print(f"Margin: {sugar.margin:.1f}%")

transport = Expense("Transport", 600, "2026-12-15", "Delivery to shop")
print(transport)
print(transport.date, transport.amount)

for bad in [lambda: Expense("Rent", -5), lambda: Expense("", 100)]:
    try:
        bad()
    except ValueError as error:
        print("Caught:", error)