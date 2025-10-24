balance = 1000  # Starting balance

print("Welcome to the Simple ATM!")

# User has 3 attempts
for attempt in range(3):
    print("\n--- ATM Menu ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Select an option (1-4): ")

    if choice == "1":
        print(f"Your current balance is: ${balance}")
    
    elif choice == "2":
        amount = float(input("Enter amount to deposit: $"))
        if amount > 0:
            balance += amount
            print(f"${amount} deposited. New balance: ${balance}")
        else:
            print("Invalid deposit amount.")
    
    elif choice == "3":
        amount = float(input("Enter amount to withdraw: $"))
        if 0 < amount <= balance:
            balance -= amount
            print(f"${amount} withdrawn. New balance: ${balance}")
        else:
            print("Invalid or insufficient funds.")
    
    elif choice == "4":
        print("Thank you for using the ATM. Goodbye!")
        break  # Exit the loop
    
    else:
        print("Invalid selection. Please choose 1-4.")
        continue  # Skip to the next loop iteration

print("Session ended.")
