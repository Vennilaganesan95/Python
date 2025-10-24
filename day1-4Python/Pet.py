# Pet Adoption Form

def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            else:
                print("Please enter a non-negative integer.")
        except ValueError:
            print("Invalid input. Please enter an integer.")

def get_yes_no(prompt):
    while True:
        value = input(prompt).strip().lower()
        if value in ['yes', 'y']:
            return True
        elif value in ['no', 'n']:
            return False
        else:
            print("Please enter 'yes' or 'no'.")

# Collect inputs with validation
pet_name = get_non_empty_input("Enter pet's name: ")
pet_age = get_positive_int("Enter pet's age (in years): ")
breed = get_non_empty_input("Enter pet's breed: ")
owner_name = get_non_empty_input("Enter owner's name: ")
is_vaccinated = get_yes_no("Is the pet vaccinated? (yes/no): ")

# Display summary using f-string
vaccinated_status = "Yes" if is_vaccinated else "No"
print("\n--- Pet Adoption Summary ---")
print(f"Pet Name       : {pet_name}")
print(f"Pet Age        : {pet_age} year(s)")
print(f"Breed          : {breed}")
print(f"Owner Name     : {owner_name}")
print(f"Vaccinated     : {vaccinated_status}")
print("------------------------------")
