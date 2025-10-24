# Expenses: {date: {"food": amt, "transport": amt, "misc": amt}}
expenses = {
    "2025-08-01": {"food": 180, "transport": 50, "misc": 20},
    "2025-08-02": {"food": 220, "transport": 40, "misc": 30},
    "2025-08-03": {"food": 150, "transport": 60, "misc": 10},
    "2025-08-04": {"food": 210, "transport": 55, "misc": 25},
}

# Calculate daily total expenses
def daily_totals():
    print("\nDaily Totals:")
    for date, items in expenses.items():
        total = sum(items.values())
        print(f"{date}: ${total:.2f}")

# Calculate monthly total
def monthly_total():
    total = sum(sum(items.values()) for items in expenses.values())
    print(f"\nMonthly Total: ${total:.2f}")

# Filter days with highest spending (above a threshold)
def days_high_spending(threshold):
    print(f"\nDays with spending over ${threshold}:")
    for date, items in expenses.items():
        total = sum(items.values())
        if total > threshold:
            print(f"{date}: ${total:.2f}")

# Replicate structure for a new month using copy() and update()
def replicate_for_new_month():
    new_month = {}
    for date in expenses.keys():
        new_date = "2025-09" + date[7:]  # Change month to September, keep day
        new_month[new_date] = expenses[date].copy()  # shallow copy to avoid reference issues
    print("\nNew month expenses initialized:")
    for date in new_month:
        print(date, new_month[date])
    return new_month

# Dictionary comprehension to extract days with food > 200
high_food_days = {date: items for date, items in expenses.items() if items.get("food", 0) > 200}

# Example usage
daily_totals()
monthly_total()
days_high_spending(250)
new_month_expenses = replicate_for_new_month()

print("\nDays with food expenses > 200:")
for date, items in high_food_days.items():
    print(f"{date}: Food = ${items['food']}")
