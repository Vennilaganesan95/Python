# Inventory: {item_name: {"stock": ..., "min_required": ..., "supplier": ...}}
inventory = {
    "Apples": {"stock": 50, "min_required": 20, "supplier": "FreshFarms"},
    "Bananas": {"stock": 10, "min_required": 15, "supplier": "Tropics Co."},
    "Oranges": {"stock": 25, "min_required": 25, "supplier": "Citrus Ltd."},
    "Tomatoes": {"stock": 5, "min_required": 10, "supplier": "VeggieMart"},
}

# Alert items below minimum stock
def alert_low_stock():
    print("Items below minimum stock level:")
    for item, info in inventory.items():
        if info["stock"] < info["min_required"]:
            print(f"{item}: Stock={info['stock']} (Min Required: {info['min_required']})")

# Add new item using setdefault()
def add_item(item_name, stock, min_required, supplier):
    entry = inventory.setdefault(item_name, {"stock": stock, "min_required": min_required, "supplier": supplier})
    if entry != {"stock": stock, "min_required": min_required, "supplier": supplier}:
        print(f"Item '{item_name}' already exists.")
    else:
        print(f"Added item '{item_name}' with stock {stock}.")

# Delete discontinued items
def delete_item(item_name):
    removed = inventory.pop(item_name, None)
    if removed:
        print(f"Deleted item '{item_name}'.")
    else:
        print(f"Item '{item_name}' not found.")

# Export low-stock items using dictionary comprehension
def export_low_stock():
    low_stock = {item: info for item, info in inventory.items() if info["stock"] < info["min_required"]}
    print("\nLow-stock items exported:")
    for item, info in low_stock.items():
        print(f"{item}: {info}")
    return low_stock

# Example usage
alert_low_stock()
add_item("Grapes", 30, 15, "FruitKing")
add_item("Apples", 60, 20, "FreshFarms")  # Already exists
delete_item("Tomatoes")
low_stock_items = export_low_stock()
