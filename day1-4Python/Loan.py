# Loan Eligibility Checker

# Input from user
age = int(input("Enter your age: "))
salary = float(input("Enter your monthly salary: ₹"))
has_defaulted = input("Have you ever defaulted on a loan? (yes/no): ").lower()

# Convert default input to boolean
previous_default = True if has_defaulted == "yes" else False

# Check eligibility
if 21 <= age <= 60:
    if salary > 25000:
        if previous_default is not True:
            print("✅ You are eligible for the loan.")
        else:
            print("❌ You are not eligible due to previous loan default.")
    else:
        print("❌ You are not eligible due to low salary.")
else:
    print("❌ You are not eligible due to age criteria.")
