# Email Duplicate Remover

# Step 1: Import contacts from a list (with duplicates)
contacts_list = [
    "alice@example.com",
    "bob@example.com",
    "alice@example.com",
    "charlie@example.com",
    "bob@example.com"
]

print("Original List with duplicates:")
print(contacts_list)

# Step 2: Convert to a set to remove duplicates
contacts_set = set(contacts_list)
print("\nUnique contacts (Set):")
print(contacts_set)

# Step 3: Export the cleaned set back to a list
cleaned_contacts = list(contacts_set)
print("\nCleaned Contact List (List):")
print(cleaned_contacts)

# Step 4: Check if a certain email is present
search_email = "alice@example.com"
if search_email in contacts_set:  # using 'in'
    print(f"\n'{search_email}' is in the contact list.")
else:
    print(f"\n'{search_email}' is NOT in the contact list.")
