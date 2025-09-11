# Bank Transaction History Tracker

transactions = []  # Each transaction: ("Type", amount)

while True:
    print("\n--- Bank Transaction History Tracker ---")
    print("1. Add Transaction")
    print("2. Remove Transaction")
    print("3. View Last 5 Transactions")
    print("4. Calculate Total Credit & Debit")
    print("5. View All Transactions")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":  # Add transaction
        t_type = input("Enter type (credit/debit): ").lower()
        if t_type in ("credit", "debit"):
            amount = float(input("Enter amount: "))
            transactions.append((t_type, amount))
            print(f"✅ {t_type.capitalize()} of {amount} added.")
        else:
            print("⚠ Invalid type. Please enter 'credit' or 'debit'.")

    elif choice == "2":  # Remove transaction
        if transactions:
            for i, (t_type, amt) in enumerate(transactions, start=1):
                print(f"{i}. {t_type.capitalize()} - {amt}")
            try:
                index = int(input("Enter transaction number to remove: ")) - 1
                removed = transactions.pop(index)
                print(f"🗑 Removed: {removed[0].capitalize()} - {removed[1]}")
            except (ValueError, IndexError):
                print("⚠ Invalid selection.")
        else:
            print("📭 No transactions to remove.")

    elif choice == "3":  # Last 5 transactions
        if transactions:
            print("\n📜 Last 5 Transactions:")
            for t_type, amt in transactions[-5:]:  # slicing
                print(f"- {t_type.capitalize()} of {amt}")
        else:
            print("📭 No transactions found.")

    elif choice == "4":  # Total credit & debit
        total_credit = 0
        total_debit = 0
        for t_type, amt in transactions:
            if t_type == "credit":
                total_credit += amt
            elif t_type == "debit":
                total_debit += amt
        print(f"💰 Total Credit: {total_credit}")
        print(f"💸 Total Debit: {total_debit}")

    elif choice == "5":  # View all
        if transactions:
            print("\n📋 All Transactions:")
            for t_type, amt in transactions:
                prin
