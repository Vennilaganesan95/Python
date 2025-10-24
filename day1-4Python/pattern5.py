# Ask user for number of rows
rows = input("Enter the number of rows: ")

# Input validation
while not rows.isdigit():
    print("❌ Please enter a valid positive number.")
    rows = input("Enter the number of rows: ")

rows = int(rows)

# Initialize outer loop variable
i = 1

while i <= rows:
    j = 1  # Inner loop variable
    while j <= i:
        print("*", end=" ")
        j += 1
    print()  # Move to the next line after each row
    i += 1
