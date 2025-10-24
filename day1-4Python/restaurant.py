# Restaurant Bill Splitter

# Input total amount and number of people
total_amount = float(input("Enter total bill amount (₹): "))
num_people = int(input("Enter number of people: "))

# Apply 10% GST
gst = 0.10 * total_amount
total_with_gst = total_amount + gst

# Calculate amount per person
amount_per_person = total_with_gst / num_people

# Output results
print(f"Total Bill (including 10% GST): ₹{total_with_gst:.2f}")
print(f"Each person should pay: ₹{amount_per_person:.2f}")
