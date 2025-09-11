# Temperature Analyzer

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temperatures = []

print("🌡️ Enter temperatures for the week:")

# Store 7-day temperature data
for day in days:
    while True:
        try:
            temp = float(input(f"Temperature on {day}: "))
            temperatures.append(temp)
            break
        except ValueError:
            print("⚠ Please enter a valid number.")

# Calculate average temperature
average_temp = sum(temperatures) / len(temperatures)

# Find hottest and coldest day
max_temp = max(temperatures)
min_temp = min(temperatures)
max_day = days[temperatures.index(max_temp)]
min_day = days[temperatures.index(min_temp)]

print(f"\n📊 Weekly Temperature Summary:")
print(f"Average Temperature: {average_temp:.2f}")
print(f"Hottest Day: {max_day} with {max_temp}°")
print(f"Coldest Day: {min_day} with {min_temp}°")

# Print temperatures above average using list comprehension
above_avg = [(days[i], temp) for i, temp in enumerate(temperatures) if temp > average_temp]

if above_avg:
    print("\n🔥 Days with temperatures above average:")
    for day, temp in above_avg:
        print(f"{day}: {temp}°")
else:
    print("\nNo days with temperature above average.")
