def bmi_checker(weight=0, height=0, unit="metric"):
    """
    weight: in kg (metric) or lbs (imperial)
    height: in meters (metric) or inches (imperial)
    unit  : 'metric' (kg/m) or 'imperial' (lbs/inches)
    """

    # Input validation
    if type(weight) not in (int, float) or type(height) not in (int, float):
        return "Error: Weight and height must be numbers."
    if weight <= 0 or height <= 0:
        return "Error: Weight and height must be positive."

    # Inner function for health classification
    def classify_bmi(bmi_value):
        if bmi_value < 18.5:
            return "Underweight"
        elif 18.5 <= bmi_value < 25:
            return "Normal weight"
        elif 25 <= bmi_value < 30:
            return "Overweight"
        else:
            return "Obese"

    # BMI calculation
    if unit.lower() == "metric":
        bmi = weight / (height ** 2)
    elif unit.lower() == "imperial":
        bmi = (weight / (height ** 2)) * 703
    else:
        return "Error: Unit must be 'metric' or 'imperial'."

    # Get classification
    status = classify_bmi(bmi)

    # Show type() usage
    print(f"Data types: weight={type(weight)}, height={type(height)}")

    return bmi, status


# Example usage
bmi_value, health_status = bmi_checker(70, 1.75)  # metric default
print(f"BMI: {bmi_value:.2f} → {health_status}")

bmi_value, health_status = bmi_checker(150, 65, unit="imperial")
print(f"BMI: {bmi_value:.2f} → {health_status}")
