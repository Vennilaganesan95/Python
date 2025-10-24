# List of menu items: (item_id, item_name, price)
menu = [
    (1, "Burger", 5.99),
    (2, "Pizza", 8.49),
    (3, "Salad", 4.50),
    (4, "Pasta", 7.25),
    (5, "Ice Cream", 3.99),
]

# 1. Display formatted menu using for loop
print("Restaurant Menu:\n")
for item_id, item_name, price in menu:
    print(f"{item_id}. {item_name} - ${price:.2f}")

# 2. Find the most expensive item using max() and lambda
most_expensive = max(menu, key=lambda x: x[2])
print(f"\nMost expensive item: {most_expensive[1]} at ${most_expensive[2]:.2f}")

# 3. Immutability enforced by using tuples - direct price change will raise error
# Example (commented to avoid error):
# menu[0][2] = 6.99  # TypeError: 'tuple' object does not support item assignment
