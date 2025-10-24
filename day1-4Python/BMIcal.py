# BMI Calculator

# Input height and weight
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# Calculate BMI
bmi = weight / (height ** 2)

# Classify BMI
if bmi < 18.5:
    status = "Underweight"
elif bmi <= 24.9:
    status = "Normal"
else:
    status = "Overweight"

# Output result
print(f"Your BMI is: {bmi:.2f}")
print(f"Health Status: {status}")
