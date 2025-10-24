# List of bus schedules: (bus_no, departure_time, arrival_time, (stops))
schedules = [
    (101, "08:00", "10:00", ("Stop1", "Stop2", "Stop3")),
    (102, "09:30", "11:30", ("StopA", "StopB", "StopC")),
    (103, "10:15", "12:45", ("StopX", "StopY", "StopZ")),
]

print("Bus Schedule Reports:\n")

# Display entire schedule using unpacking
for schedule in schedules:
    bus_no, dep_time, arr_time, stops = schedule
    print(f"Bus No: {bus_no}")
    print(f"Departure: {dep_time}")
    print(f"Arrival: {arr_time}")
    print(f"Stops: {', '.join(stops)}")
    print("-" * 30)

# Extract time and stops using slicing and indexing (example: first schedule)
first_schedule = schedules[0]
print("\nExtracted info from first schedule:")
print("Departure time:", first_schedule[1])
print("Arrival time:", first_schedule[2])
print("First stop:", first_schedule[3][0])
print("All stops:", first_schedule[3])

# Simulate update by replacing old tuple with a new one
# Let's update bus_no 102's departure time and stops
updated_schedules = []
for schedule in schedules:
    if schedule[0] == 102:
        updated_schedule = (102, "10:00", schedule[2], ("StopA", "StopB", "StopD", "StopE"))
        updated_schedules.append(updated_schedule)
    else:
        updated_schedules.append(schedule)

print("\nUpdated Schedules:")
for schedule in updated_schedules:
    bus_no, dep_time, arr_time, stops = schedule
    print(f"Bus No: {bus_no}, Departure: {dep_time}, Arrival: {arr_time}, Stops: {', '.join(stops)}")
