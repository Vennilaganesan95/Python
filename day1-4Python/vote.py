# Voting Eligibility Checker

# Get user input
age = int(input("Enter your age: "))
nationality = input("Enter your nationality: ")

# Check voting eligibility
if age >= 18 and nationality.lower() == "indian":
    print("You are eligible to vote in India.")
else:
    print("Sorry, you are not eligible to vote.")
