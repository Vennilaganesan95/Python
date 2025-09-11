"""
Invoice Generator
- Uses %, .format(), and f-strings
- Aligns columns and formats currency
"""

# Sample invoice data
items = [
    {"name": "Laptop", "qty": 1, "price": 750.50},
    {"name": "Mouse", "qty": 2, "price": 25.99},
    {"name": "Keyboard", "qty": 1, "price": 49.99}
]

# Header using old-style %
print("%-15s %-10s %-10s %-10s" % ("Item", "Quantity", "Price", "Total"))
print("-" * 50)

# Rows using .format()
total_amount = 0
for item in items:
    total = item["qty"] * item["price"]
    total_amount += total
    print("{:<15} {:<10} {:<10.2f} {:<10.2f}".format(
        item["name"], item["qty"], item["price"], total
    ))

print("-" * 50)

# Footer using f-strings
print(f"{'Grand Total':<15} {'':<10} {'':<10} ${total_amount:,.2f}")
