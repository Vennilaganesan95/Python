# BMI Calculator

# Get user input for weight and height, converting to float
weight = float(input("Enter your weight in kilograms (kg): "))
height = float(input("Enter your height in meters (m): "))

# Calculate BMI: weight divided by height squared
bmi = weight / (height ** 2)

# Display the types of each variable
print("\nData types of the inputs and calculation:")
print(f"Weight: {weight} (Type: {type(weight)})")
print(f"Height: {height} (Type: {type(height)})")
print(f"BMI: {bmi:.2f} (Type: {type(bmi)})")

# Print BMI with 2 decimal places using f-string
print(f"\nYour Body Mass Index (BMI) is: {bmi:.2f}")
