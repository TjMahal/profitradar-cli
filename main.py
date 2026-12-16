from profitradar.storage import load_shop, save_shop

shop = load_shop()
print(len(shop.products), "products,", len(shop.sales), "sales")
print(shop.sales[0])
print("Sugar appears in", len(shop.find_product("Sugar 1kg").sales), "sales")
save_shop(shop)