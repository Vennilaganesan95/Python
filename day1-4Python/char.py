# Step 1: Take input string
text = input("Enter a string: ")

# Step 2: Use set to get unique characters
unique_chars = set(text)

print("\n--- Character Frequency ---")
for char in unique_chars:
    count = text.count(char)  # You can also use a nested loop to count
    print(f"'{char}': {count}")
