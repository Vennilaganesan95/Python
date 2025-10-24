# List of customers with nested tuples: (account_number, name, (balance, status))
customers = [
    (1001, "Alice", (5000.00, "Active")),
    (1002, "Bob", (3000.50, "Inactive")),
    (1003, "Charlie", (7200.75, "Active"))
]

print("Customer Account Reports:\n")

for customer in customers:
    account_num, name, (balance, status) = customer  # unpacking nested tuple
    
    print(f"Account Number: {account_num}")
    print(f"Name: {name}")
    print(f"Balance: ${balance:.2f}")
    print(f"Status: {status}")
    print("-" * 30)

# Trying to modify balance directly will raise an error (uncomment to test)
# customers[0][2][0] = 6000.00  # TypeError: 'tuple' object does not support item assignment

# You can replace entire customer tuple to "update" data immutably
updated_customers = []
for customer in customers:
    if customer[0] == 1002:
        # create a new tuple with updated balance and status
        updated_customers.append((customer[0], customer[1], (3500.00, "Active")))
    else:
        updated_customers.append(customer)

print("\nUpdated Customer List:")
for customer in updated_customers:
    print(customer)
