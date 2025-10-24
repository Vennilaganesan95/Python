# List of products: (product_id, name, price, in_stock)
products = [
    (101, "Laptop", 1200.50, True),
    (102, "Mouse", 25.75, True),
    (103, "Keyboard", 45.00, False),
    (104, "Monitor", 300.00, True),
    (105, "USB Cable", 10.00, True),
]

# 1. Calculate total inventory value (price of in-stock products)
total_value = 0
for product in products:
    product_id, name, price, in_stock = product
    if in_stock:
        total_value += price

print(f"Total inventory value of in-stock products: ${total_value:.2f}")

# 2. Filter products that are out of stock
out_of_stock = [p for p in products if not p[3]]
print("\nOut of stock products:")
for product in out_of_stock:
    print(f"Product ID: {product[0]}, Name: {product[1]}")

# 3. Sort products by price
sorted_by_price = sorted(products, key=lambda x: x[2])
print("\nProducts sorted by price:")
for product in sorted_by_price:
    print(f"{product[1]} - ${product[2]:.2f}")

# 4. Print detailed report with unpacked tuple values
print("\nDetailed Product Report:")
for product in products:
    product_id, name, price, in_stock = product
    stock_status = "In Stock" if in_stock else "Out of Stock"
    print(f"ID: {product_id}, Name: {name}, Price: ${price:.2f}, Status: {stock_status}")
