# Global contact storage
contacts = {}


# Function to add a new contact
def add_contact(name, *numbers, **optional_fields):
    contacts[name] = {
        "numbers": list(numbers),
        **optional_fields
    }
    print(f"Contact '{name}' added successfully.")


# Function to update an existing contact
def update_contact(name, *numbers, **optional_fields):
    if name not in contacts:
        print(f"Contact '{name}' not found.")
        return
    if numbers:
        contacts[name]["numbers"] = list(numbers)
    if optional_fields:
        contacts[name].update(optional_fields)
    print(f"Contact '{name}' updated successfully.")


# Function to search for a contact
def search_contact(name):
    # Nested function for search logic
    def find_contact(n):
        return contacts.get(n, None)

    result = find_contact(name)
    if result:
        print(f"Contact found: {name} → {result}")
        return result
    else:
        print(f"Contact '{name}' not found.")
        return None


# Function to delete a contact
def delete_contact(name):
    if name in contacts:
        del contacts[name]
        print(f"Contact '{name}' deleted successfully.")
    else:
        print(f"Contact '{name}' not found.")


# Example usage
add_contact("Alice", "1234567890", "9876543210", email="alice@example.com", address="123 Street")
add_contact("Bob", "5551112222")

search_contact("Alice")

update_contact("Bob", "1112223333", email="bob@example.com")

delete_contact("Alice")

print("\n=== All Contacts ===")
for name, details in contacts.items():
    print(f"{name}: {details}")
