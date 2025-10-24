# Grocery Bill Calculator

# Input product details
product_name = input("Enter product name: ")
quantity = int(input("Enter quantity: "))
unit_price = float(input("Enter unit price: "))

# Calculate total bill
total_bill = quantity * unit_price

# Display types of variables
print("\nData types:")
print(f"Product Name: {type(product_name)}")
print(f"Quantity: {type(quantity)}")
print(f"Unit Price: {type(unit_price)}")
print(f"Total Bill: {type(total_bill)}")

# Display formatted output using f-string
print(f"\nGrocery Bill:\nProduct: {product_name}\nQuantity: {quantity}\nUnit Price: ${unit_price:.2f}\nTotal Bill: ${total_bill:.2f}")
