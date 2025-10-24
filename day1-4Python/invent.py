# Step 1: Input product names
products = input("Enter product names separated by commas: ").split(',')

# Step 2: Input corresponding quantities
quantities_input = input("Enter corresponding quantities separated by commas: ").split(',')

# Step 3: Convert quantities to integers
quantities = [int(q.strip()) for q in quantities_input]

# Step 4: Use zip to combine and summarize
print("\n--- Inventory Summary ---")
total_stock = 0

for name, qty in zip(products, quantities):
    name = name.strip()
    print(f"Product: {name.ljust(15)} Quantity: {qty}")
    total_stock += qty

print(f"\nTotal Stock Across All Products: {total_stock}")
