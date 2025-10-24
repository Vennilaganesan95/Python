# Global balance variable
balance = 0.0

# Transaction log list
transaction_log = []


# Function to deposit money
def deposit(amount, **details):
    global balance
    balance += amount
    transaction_log.append({"type": "Deposit", "amount": amount, **details})
    print(f"Deposited: ${amount:.2f} | New Balance: ${balance:.2f}")


# Function to withdraw money
def withdraw(amount, **details):
    global balance
    if amount > balance:
        print("Insufficient funds!")
        return
    balance -= amount
    transaction_log.append({"type": "Withdrawal", "amount": amount, **details})
    print(f"Withdrew: ${amount:.2f} | New Balance: ${balance:.2f}")


# Function to check balance
def check_balance():
    print(f"Current Balance: ${balance:.2f}")


# Placeholder for future transactions
def loan(**kwargs):
    pass  # Future loan feature will be implemented here


# Example Usage
deposit(500, source="Cash", date="2025-08-08")
withdraw(200, method="ATM", date="2025-08-09")
check_balance()

print("\n=== Transaction Log ===")
for t in transaction_log:
    print(t)
