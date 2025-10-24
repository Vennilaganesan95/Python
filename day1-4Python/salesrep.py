# Day names for reference
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

sales = []

# Step 1: Input sales for each day
for i in range(7):
    amount = float(input(f"Enter sales for {days[i]}: "))
    sales.append(amount)

# Step 2: Calculate total and average
total_sales = 0
max_sale = sales[0]
max_day_index = 0

for i in range(7):
    total_sales += sales[i]
    
    if sales[i] > max_sale:
        max_sale = sales[i]
        max_day_index = i

average_sales = total_sales / 7

# Step 3: Print report
print("\n--- Weekly Sales Report ---")
for i in range(7):
    print(f"{days[i]}: ${sales[i]}")

print(f"\nTotal Sales   : ${total_sales}")
print(f"Average Sales : ${average_sales:.2f}")
print(f"Highest Sale  : ${max_sale} on {days[max_day_index]}")
