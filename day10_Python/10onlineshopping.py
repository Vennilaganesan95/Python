# Shopping cart: {item_name: {"quantity": x, "price": y}}
cart = {
    "Laptop": {"quantity": 1, "price": 1200},
    "Mouse": {"quantity": 2, "price": 25},
    "Keyboard": {"quantity": 1, "price": 45},
}

# Add or update an item
def add_or_update_item(item, quantity, price):
    if item in cart:
        cart[item]["quantity"] += quantity
        cart[item]["price"] = price  # Update price if changed
        print(f"Updated {item}: quantity {cart[item]['quantity']}, price ${price}")
    else:
        cart[item] = {"quantity": quantity, "price": price}
        print(f"Added {item} to cart")

# Remove an item
def remove_item(item):
    removed = cart.pop(item, None)
    if removed:
        print(f"Removed {item} from cart")
    else:
        print(f"Item {item} not found in cart")

# Calculate total bill
def calculate_total():
    total = sum(info["quantity"] * info["price"] for info in cart.values())
    print(f"Total bill: ${total:.2f}")
    return total

# Remove out-of-stock items (quantity <= 0)
def remove_out_of_stock():
    out_of_stock = [item for item, info in cart.items() if info["quantity"] <= 0]
    for item in out_of_stock:
        cart.pop(item)
        print(f"Removed out-of-stock item: {item}")

# Show highest value item (quantity * price)
def highest_value_item():
    if not cart:
        print("Cart is empty")
        return None
    highest_item = max(cart.items(), key=lambda x: x[1]["quantity"] * x[1]["price"])
    item_name, info = highest_item
    value = info["quantity"] * info["price"]
    print(f"Highest value item: {item_name} worth ${value:.2f}")
    return highest_item

# Show bill summary using .items()
def bill_summary():
    print("\nBill Summary:")
    for item, info in cart.items():
        print(f"{item}: Quantity={info['quantity']}, Unit Price=${info['price']}, Subtotal=${info['quantity']*info['price']:.2f}")

# Example usage
add_or_update_item("Headphones", 1, 80)
add_or_update_item("Mouse", 1, 25)
remove_item("Keyboard")
remove_out_of_stock()
bill_summary()
calculate_total()
highest_value_item()
