# ProfitRadar CLI

A command-line app that helps small shop owners track products, sales and
expenses, and see their real profit. Data is saved to a JSON file.

## Setup and run
1. Install Python 3.8 or newer.
2. Clone the repo: `git clone https://github.com/TjMahal/profitradar-cli.git`
3. Go into the folder: `cd profitradar-cli`
4. Start the app: `python3 main.py`

No third-party packages are needed. The repo includes demo data for a shop
called Njeri's Duka in `data/profitradar.json`.

## Features
- Add, view, update and delete products (with buying price, selling price and stock)
- Record sales with several products in one sale; stock reduces automatically
- Add and view expenses by category
- Report: revenue, cost of goods sold, other expenses and operating profit
- Alerts for low-margin products (under 10%) and low stock (5 or fewer)
- Product performance, lowest profit first
- Input validation and clear error messages

## Classes
| Class | File | Role |
|---|---|---|
| Shop | models/shop.py | Holds the products, sales and expenses |
| Product | models/product.py | A product: name, prices, stock |
| Transaction | models/transaction.py | Parent class: date and amount |
| Sale | models/sale.py | Child of Transaction: a purchase with items |
| Expense | models/expense.py | Child of Transaction: a running cost |
| SaleItem | models/sale_item.py | One product line inside a sale |

## Relationships
**One-to-many**
- `Shop` to `Product`: one shop has many products (`shop.products`, `shop.add_product()`).
- `Shop` to `Sale` and `Shop` to `Expense`: one shop has many sales and expenses.
- `Sale` to `SaleItem`: one sale has many items (`sale.items`, `sale.add_item()`).

**Many-to-many**
- `Product` and `Sale`: one sale can contain many products and one product can
  appear in many sales. The bridge class is `SaleItem`, which also stores the
  quantity and the prices at the time of the sale. From a sale you get its
  products with `sale.products`, and from a product you get its sales with
  `product.sales`.

## Inheritance
`Transaction` is the parent class. It holds the date and defines `amount`,
`describe()` and `__str__`. `Sale` and `Expense` both inherit from it using
`super().__init__()`:
- `Expense` overrides `amount` (a stored value) and `describe()` (adds category and note).
- `Sale` overrides `amount` (the sum of its items) and `describe()` (adds item names).

## Encapsulation
Attributes are stored with a leading underscore (for example `_buy_price`) and
accessed through `@property` getters and setters that validate the data
(no negative prices, no empty names, whole-number stock). Lists such as
`shop.products` return copies so outside code cannot change them directly.

## JSON persistence
`storage.py` saves and loads `data/profitradar.json`. Each class has a `to_dict()`
method, and `Shop.from_dict()` rebuilds everything. Sale items refer to products
by their unique name, so the links between objects are rebuilt when the file is loaded.

## Project structure
```
main.py                  starts the app
profitradar/
  cli.py                 menus and prompts
  prompts.py             reusable input helpers
  reports.py             totals, alerts and performance
  storage.py             JSON save and load
  validators.py          shared number checks
  models/                one class per file
data/profitradar.json    demo data
```

## How profit is calculated
- Revenue = quantity x selling price for every sale
- Cost of goods sold = quantity x buying price for every sale
- Operating profit = revenue - cost of goods sold - other expenses
- Margin = (selling price - buying price) / selling price x 100