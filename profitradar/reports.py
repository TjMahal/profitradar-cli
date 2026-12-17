LOW_MARGIN = 10
LOW_STOCK = 5


def total_revenue(shop):
    return sum(sale.amount for sale in shop.sales)


def total_cost_of_goods(shop):
    return sum(sale.cost for sale in shop.sales)


def total_expenses(shop):
    return sum(expense.amount for expense in shop.expenses)


def operating_profit(shop):
    return total_revenue(shop) - total_cost_of_goods(shop) - total_expenses(shop)

def get_alerts(shop):
    alerts = []
    for product in shop.products:
        if product.margin < LOW_MARGIN:
            alerts.append(
                f"Low margin: {product.name} earns only {product.margin:.1f}% "
                f"(limit {LOW_MARGIN}%)."
            )
        if product.stock == 0:
            alerts.append(f"Out of stock: {product.name}.")
        elif product.stock <= LOW_STOCK:
            alerts.append(f"Low stock: {product.name} has only {product.stock} left.")
    return alerts

def product_performance(shop):
    """Profit per product, lowest first. Uses the product-to-sale relationship."""
    rows = []
    for product in shop.products:
        items = product.sale_items
        if not items:
            continue
        revenue = sum(item.total for item in items)
        profit = sum(item.profit for item in items)
        rows.append(
            {
                "name": product.name,
                "sold": sum(item.quantity for item in items),
                "revenue": revenue,
                "profit": profit,
                "margin": profit / revenue * 100 if revenue else 0.0,
            }
        )
    return sorted(rows, key=lambda row: row["profit"])