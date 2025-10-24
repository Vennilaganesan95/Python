# Simple Invoice Generator

# Input product details from user
product_name = input("Enter the product name: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per unit: "))

# Calculate total cost
total = quantity * price

# Display invoice using f-string
print("\n------- Invoice -------")
print(f"Product   : {product_name}")
print(f"Quantity  : {quantity}")
print(f"Unit Price: ${price:.2f}")
print(f"Total     : ${total:.2f}")
print("------------------------")
