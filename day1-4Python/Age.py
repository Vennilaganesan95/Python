# Age Calculator

# Get the user's birth year as input and convert to integer
birth_year = int(input("Enter your birth year: "))

# Check the type of the variable
print(f"Birth year type: {type(birth_year)}")

# Define or input the current year (hardcoded here)
current_year = 2025

# Calculate age
age = current_year - birth_year

# Display result using f-string
print(f"You are {age} years old in {current_year}.")
