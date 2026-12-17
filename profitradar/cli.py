from profitradar import reports
from profitradar.models.expense import Expense
from profitradar.models.product import Product
from profitradar.models.sale import Sale
from profitradar.prompts import (
    ask_date,
    ask_number,
    ask_text,
    ask_whole_number,
    ask_yes_no,
)
from profitradar.storage import save_shop

EXPENSE_CATEGORIES = ["Rent", "Transport", "Salaries", "Electricity", "Packaging", "Other"]

MENU = """
=== ProfitRadar ===
1. Add product
2. View products
3. Update product
4. Delete product
5. Record sale
6. View sales
7. Add expense
8. View expenses
9. Report and alerts
0. Save and exit
"""


def show_products(shop):
    products = shop.products
    if not products:
        print("No products yet.")
        return
    for number, product in enumerate(products, start=1):
        print(f"{number}. {product} | margin {product.margin:.1f}%")


def choose_product(shop):
    products = shop.products
    if not products:
        print("No products yet.")
        return None
    show_products(shop)
    number = ask_whole_number("Product number", minimum=1)
    if number > len(products):
        print("There is no product with that number.")
        return None
    return products[number - 1]


def add_product(shop):
    name = ask_text("Product name")
    buy_price = ask_number("Buying price")
    sell_price = ask_number("Selling price")
    stock = ask_whole_number("Stock", minimum=0)
    try:
        shop.add_product(Product(name, buy_price, sell_price, stock))
    except ValueError as error:
        print(f"Could not add product: {error}")
        return
    save_shop(shop)
    print("Product added.")


def update_product(shop):
    product = choose_product(shop)
    if product is None:
        return
    print(f"Editing {product.name}. Press Enter to keep the current value.")
    try:
        product.buy_price = ask_number("Buying price", default=product.buy_price)
        product.sell_price = ask_number("Selling price", default=product.sell_price)
        product.stock = ask_whole_number("Stock", minimum=0, default=product.stock)
    except ValueError as error:
        print(f"Could not update product: {error}")
        return
    save_shop(shop)
    print("Product updated.")


def delete_product(shop):
    product = choose_product(shop)
    if product is None:
        return
    if not ask_yes_no(f"Delete {product.name}?"):
        return
    try:
        shop.remove_product(product)
    except ValueError as error:
        print(f"Could not delete: {error}")
        return
    save_shop(shop)
    print("Product deleted.")


def record_sale(shop):
    if not shop.products:
        print("Add a product first.")
        return
    sale = Sale(ask_date("Sale date"))
    while True:
        product = choose_product(shop)
        if product is not None:
            quantity = ask_whole_number("Quantity", minimum=1)
            try:
                sale.add_item(product, quantity)
                print(f"Added {quantity} x {product.name}.")
            except ValueError as error:
                print(f"Could not add item: {error}")
        if not ask_yes_no("Add another product to this sale?"):
            break
    if not sale.items:
        print("No items added, sale cancelled.")
        return
    shop.record_sale(sale)
    save_shop(shop)
    print(f"Sale recorded: KSh {sale.amount:,.0f}, profit KSh {sale.profit:,.0f}")


def view_sales(shop):
    sales = sorted(shop.sales, key=lambda sale: sale.date, reverse=True)
    if not sales:
        print("No sales yet.")
        return
    for sale in sales:
        print(f"{sale} | profit KSh {sale.profit:,.0f}")


def add_expense(shop):
    for number, category in enumerate(EXPENSE_CATEGORIES, start=1):
        print(f"{number}. {category}")
    choice = ask_whole_number("Category number", minimum=1)
    if choice > len(EXPENSE_CATEGORIES):
        print("There is no category with that number.")
        return
    amount = ask_number("Amount (KSh)", minimum=0.01)
    when = ask_date("Date")
    note = ask_text("Note (optional)", allow_empty=True)
    try:
        shop.add_expense(Expense(EXPENSE_CATEGORIES[choice - 1], amount, when, note))
    except ValueError as error:
        print(f"Could not add expense: {error}")
        return
    save_shop(shop)
    print("Expense added.")


def view_expenses(shop):
    expenses = sorted(shop.expenses, key=lambda expense: expense.date, reverse=True)
    if not expenses:
        print("No expenses yet.")
        return
    for expense in expenses:
        print(expense)
    print(f"Total expenses: KSh {reports.total_expenses(shop):,.0f}")


def show_report(shop):
    print(f"\n--- {shop.name} ---")
    print(f"Revenue:             KSh {reports.total_revenue(shop):,.0f}")
    print(f"Cost of goods sold:  KSh {reports.total_cost_of_goods(shop):,.0f}")
    print(f"Other expenses:      KSh {reports.total_expenses(shop):,.0f}")
    print(f"Operating profit:    KSh {reports.operating_profit(shop):,.0f}")

    print("\nAlerts:")
    alerts = reports.get_alerts(shop)
    if not alerts:
        print("  None. Margins and stock look fine.")
    for alert in alerts:
        print(f"  - {alert}")

    print("\nProduct performance (lowest profit first):")
    rows = reports.product_performance(shop)
    if not rows:
        print("  Record a sale to see this.")
    for row in rows:
        print(
            f"  {row['name']:<18} sold {row['sold']:>4}  "
            f"revenue {row['revenue']:>8,.0f}  profit {row['profit']:>7,.0f}  "
            f"margin {row['margin']:>5.1f}%"
        )


def run(shop):
    actions = {
        "1": add_product,
        "2": show_products,
        "3": update_product,
        "4": delete_product,
        "5": record_sale,
        "6": view_sales,
        "7": add_expense,
        "8": view_expenses,
        "9": show_report,
    }
    print("Welcome to ProfitRadar")
    try:
        while True:
            print(MENU)
            choice = input("Choose an option: ").strip()
            if choice == "0":
                save_shop(shop)
                print("Saved. Goodbye!")
                break
            action = actions.get(choice)
            if action is None:
                print("Please choose a number from the menu.")
            else:
                action(shop)
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")