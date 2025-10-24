# List to store GPS coordinates as tuples (latitude, longitude)
gps_log = [
    (23.5870, 58.4083),
    (23.5881, 58.4090),
    (23.5892, 58.4101),
    (23.5903, 58.4112),
    (23.5914, 58.4123),
    (23.5925, 58.4134),
    (23.5936, 58.4145),
]

# 1. Show all logged GPS coordinates
print("All GPS Locations:")
for idx, coord in enumerate(gps_log, start=1):
    lat, lon = coord  # unpacking
    print(f"Location {idx}: Latitude = {lat}, Longitude = {lon}")

# 2. Retrieve last 5 locations using slicing
last_5 = gps_log[-5:]
print("\nLast 5 Locations:")
for idx, coord in enumerate(last_5, start=len(gps_log) - 4):
    lat, lon = coord
    print(f"Location {idx}: Latitude = {lat}, Longitude = {lon}")

# 3. Demonstrate immutability by trying to modify a coordinate (commented to avoid error)
# gps_log[0][0] = 24.0000  # TypeError: 'tuple' object does not support item assignment

# Note: To add new locations, append new tuples to gps_log list (which is mutable).
