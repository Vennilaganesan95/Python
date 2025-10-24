# Online Store Discount Engine

# Input item cost and customer type
cost = float(input("Enter the item cost (₹): "))
customer_type = input("Are you a member? (yes/no): ").lower()

# Calculate discount
if cost > 5000 and customer_type == "yes":
    discount = 0.20 * cost
elif cost > 5000:
    discount = 0.10 * cost
else:
    discount = 0.0

# Final price after discount
final_price = cost - discount

# Output
print(f"Original Cost: ₹{cost}")
print(f"Discount Applied: ₹{discount}")
print(f"Amount to Pay: ₹{final_price}")
