# Electricity Bill Calculator

# Input units consumed
units = int(input("Enter the number of units consumed: "))
bill = 0

# Calculate bill using tiered logic
if units <= 100:
    bill = units * 1
elif units <= 300:
    bill = 100 * 1 + (units - 100) * 2
else:
    bill = 100 * 1 + 200 * 2 + (units - 300) * 5

# Output the result
print(f"Units Consumed: {units}")
print(f"Total Bill Amount: ₹{bill}")
