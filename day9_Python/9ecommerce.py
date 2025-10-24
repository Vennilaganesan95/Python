# List of orders: (order_id, customer_name, (item1, item2, item3))
orders = [
    (101, "Alice", ("Laptop", "Mouse", "Keyboard")),
    (102, "Bob", ("Smartphone", "Charger", "Earphones")),
    (103, "Charlie", ("Monitor", "HDMI Cable", "USB Hub")),
]

print("Order Reports:\n")

# Iterate through orders to generate report
for order in orders:
    order_id, customer_name, items = order  # unpack order tuple
    print(f"Order ID: {order_id}")
    print(f"Customer: {customer_name}")
    print("Items Ordered:")
    
    # Nested loop to print each item
    for item in items:
        print(f" - {item}")
    print("-" * 30)

# Trying to modify an order's items will raise an error (uncomment to test)
# orders[0][2][0] = "Tablet"  # TypeError: 'tuple' object does not support item assignment
