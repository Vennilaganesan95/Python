# Custom exception for insufficient funds
class InsufficientFundsError(Exception):
    def __init__(self, balance, withdrawal):
        super().__init__(f"Insufficient funds: Available balance ${balance}, attempted withdrawal ${withdrawal}.")

# Function to simulate ATM
def atm_simulator():
    balance = 1000.0  # initial balance

    while True:
        print("\nATM Menu:")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Select an option (1-4): ")

        try:
            choice_int = int(choice)
        except ValueError:
            print("Error: Please enter a numeric choice (1-4).")
            continue

        if choice_int == 1:
            print(f"Your current balance: ${balance:.2f}")

        elif choice_int == 2:
            try:
                amount_input = input("Enter amount to deposit: ")
                amount = float(amount_input)
                assert amount > 0, "Deposit amount must be positive."
                balance += amount
                print(f"Deposited ${amount:.2f}. New balance: ${balance:.2f}")
            except (ValueError, AssertionError) as e:
                print(f"Error: {e}")

        elif choice_int == 3:
            try:
                amount_input = input("Enter amount to withdraw: ")
                amount = float(amount_input)
                assert amount > 0, "Withdrawal amount must be positive."
                if amount > balance:
                    raise InsufficientFundsError(balance, amount)
                balance -= amount
                print(f"Withdrew ${amount:.2f}. New balance: ${balance:.2f}")
            except (ValueError, AssertionError, InsufficientFundsError) as e:
                print(f"Error: {e}")

        elif choice_int == 4:
            print("Thank you for using the ATM. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-4.")

# Run ATM simulator
if __name__ == "__main__":
    atm_simulator()
