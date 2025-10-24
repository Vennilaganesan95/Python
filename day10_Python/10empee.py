# Employee directory: {emp_id: {"name": ..., "dept": ..., "salary": ...}}
employees = {
    101: {"name": "Alice", "dept": "HR", "salary": 55000},
    102: {"name": "Bob", "dept": "IT", "salary": 65000},
    103: {"name": "Charlie", "dept": "Finance", "salary": 60000},
}

# Add new employee using setdefault() to avoid overwriting
def add_employee(emp_id, name, dept, salary):
    record = employees.setdefault(emp_id, {"name": name, "dept": dept, "salary": salary})
    if record != {"name": name, "dept": dept, "salary": salary}:
        print(f"Employee with ID {emp_id} already exists.")
    else:
        print(f"Added employee: {name}")

# Update salary or department
def update_employee(emp_id, salary=None, dept=None):
    if emp_id in employees:
        if salary is not None:
            employees[emp_id]["salary"] = salary
        if dept is not None:
            employees[emp_id]["dept"] = dept
        print(f"Updated employee ID {emp_id}")
    else:
        print(f"Employee ID {emp_id} not found.")

# Delete employee using pop()
def delete_employee(emp_id):
    removed = employees.pop(emp_id, None)
    if removed:
        print(f"Deleted employee ID {emp_id}")
    else:
        print(f"Employee ID {emp_id} not found.")

# Search employees by department
def search_by_dept(dept):
    print(f"\nEmployees in department '{dept}':")
    found = False
    for emp_id, info in employees.items():
        if info["dept"] == dept:
            print(f"ID: {emp_id}, Name: {info['name']}, Salary: {info['salary']}")
            found = True
    if not found:
        print("No employees found.")

# Example usage
add_employee(104, "Diana", "Marketing", 58000)
add_employee(102, "Eve", "IT", 62000)  # Already exists
update_employee(103, salary=63000)
delete_employee(101)
search_by_dept("IT")
