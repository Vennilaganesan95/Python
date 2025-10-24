# Function to calculate tip and split the bill
def split_bill(total_amount, tip_percent=10, *people):
    # Calculate total with tip
    total_with_tip = total_amount + (total_amount * tip_percent / 100)

    # Nested function for formatting currency
    def format_currency(amount):
        return f"${amount:.2f}"

    # Calculate each person's share
    share = total_with_tip / len(people) if people else 0

    # Lambda + map() to format each person's share
    formatted_shares = list(map(lambda p: format_currency(share), people))

    # Output formatting
    print("\n===== BILL SPLITTER =====")
    print(f"Total (without tip) : {format_currency(total_amount)}")
    print(f"Tip Percent         : {tip_percent}%")
    print(f"Total (with tip)    : {format_currency(total_with_tip)}")
    print("------------------------")
    
    for person, amount in zip(people, formatted_shares):
        print(f"{person:<12}: {amount}")
    
    print("========================\n")

    # Return total and list of shares
    return total_with_tip, share


# Example usage
total, per_person = split_bill(
    120,            # Total amount
    12,             # Tip percent
    "Alice", "Bob", "Charlie"  # Any number of people (*args)
)
