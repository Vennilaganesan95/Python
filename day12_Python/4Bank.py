# ===== Bank Account Simulation =====

class Account:
    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.__balance = balance  # Encapsulation: private attribute

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"${amount} deposited. New balance: ${self.__balance:.2f}")
        else:
            print("Deposit amount must be positive.")

    # Withdraw money (to be overridden in child classes)
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"${amount} withdrawn. New balance: ${self.__balance:.2f}")
        else:
            print("Insufficient funds or invalid amount.")

    # Transfer money to another account
    def transfer(self, target_account, amount):
        if isinstance(target_account, Account) and amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            target_account.deposit(amount)
            print(f"${amount} transferred to account {target_account.account_number}")
        else:
            print("Transfer failed. Check target account and amount.")

    # Check balance
    def get_balance(self):
        return self.__balance

    def __repr__(self):
        return f"Account({self.account_number}, Owner: {self.owner}, Balance: ${self.__balance:.2f})"


# ===== Savings Account with withdrawal limit =====
class SavingsAccount(Account):
    WITHDRAWAL_LIMIT = 1000  # Max per transaction

    def withdraw(self, amount):
        if amount > self.WITHDRAWAL_LIMIT:
            print(f"Withdrawal limit exceeded! Max per transaction: ${self.WITHDRAWAL_LIMIT}")
        else:
            super().withdraw(amount)  # Call parent method


# ===== Current Account with higher withdrawal limit =====
class CurrentAccount(Account):
    WITHDRAWAL_LIMIT = 5000  # Max per transaction

    def withdraw(self, amount):
        if amount > self.WITHDRAWAL_LIMIT:
            print(f"Withdrawal limit exceeded! Max per transaction: ${self.WITHDRAWAL_LIMIT}")
        else:
            super().withdraw(amount)


# ===== Transaction class to track activity =====
class Transaction:
    def __init__(self):
        self.history = []

    def record(self, account, action, amount):
        self.history.append(f"{account.owner} | {action} | Amount: ${amount:.2f}")

    def show_history(self):
        print("Transaction History:")
        for record in self.history:
            print(record)


# ===== Example Usage =====

# Create accounts
acc1 = SavingsAccount(101, "Vennila", 5000)
acc2 = CurrentAccount(102, "Arun", 10000)

# Transactions
transactions = Transaction()

# Deposit
acc1.deposit(500)
transactions.record(acc1, "Deposit", 500)

# Withdraw
acc1.withdraw(2000)  # Exceeds limit
acc1.withdraw(800)
transactions.record(acc1, "Withdraw", 800)

# Transfer
acc2.transfer(acc1, 2000)
transactions.record(acc2, "Transfer", 2000)

# Check balances
print(f"{acc1.owner} Balance: ${acc1.get_balance():.2f}")
print(f"{acc2.owner} Balance: ${acc2.get_balance():.2f}")

# Show transaction history
transactions.show_history()
