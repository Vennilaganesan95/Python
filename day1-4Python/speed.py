# Speed Limit Warning System

# Input speed
speed = float(input("Enter vehicle speed (km/h): "))

# Check speed category
if speed < 60:
    print("Speed Status: Slow")
elif 60 <= speed <= 100:
    print("Speed Status: Normal")
else:
    print("Speed Status: Over-speeding")
