from profitradar.models.product import Product

sugar = Product("Sugar 1Kg", 150, 190, 60)
print(sugar)
print(f"Margin: {sugar.margin:.1f}%")

try:
    sugar.sell_price = -5
except ValueError as error:
    print("Caught:", error)
    