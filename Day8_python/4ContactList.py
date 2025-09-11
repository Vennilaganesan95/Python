# Contact List Manager

contacts = []  # list to store contact names

while True:
    print("\n--- Contact List Menu ---")
    print("1. Add Contact")
    print("2. Delete Contact")
    print("3. Update Contact")
    print("4. Search Contact")
    print("5. View Sorted Contacts")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":  # Add contact
        name = input("Enter contact name: ")
        contacts.append(name)
        print(f"✅ '{name}' added to contacts.")

    elif choice == "2":  # Delete contact
        if contacts:
            for i, contact in enumerate(contacts, start=1):
                print(f"{i}. {contact}")
            try:
                index = int(input("Enter contact number to delete: ")) - 1
                removed = contacts.pop(index)
                print(f"🗑 '{removed}' removed from contacts.")
            except (ValueError, IndexError):
                print("⚠ Invalid selection.")
        else:
            print("📭 Contact list is empty.")

    elif choice == "3":  # Update contact
        if contacts:
            for i, contact in enumerate(contacts, start=1):
                print(f"{i}. {contact}")
            try:
                index = int(input("Enter contact number to update: ")) - 1
                new_name = input("Enter new contact name: ")
                contacts[index] = new_name
                print(f"✏ Updated contact to '{new_name}'.")
            except (ValueError, IndexError):
                print("⚠ Invalid selection.")
        else:
            print("📭 Contact list is empty.")

    elif choice == "4":  # Search contact
        name = input("Enter name to search: ")
        if name in contacts:
            print(f"🔍 '{name}' found in contacts.")
        else:
            print(f"❌ '{name}' not found in contacts.")

    elif choice == "5":  # View sorted contacts
        if contacts:
            print("\n📒 Sorted Contacts:")
            for i, contact in enumerate(sorted(contacts), start=1):
                print(f"{i}. {contact}")
        else:
            print("📭 Contact list is empty.")

    elif choice == "6":  # Exit
        print("👋 Exiting Contact List Manager.")
        break

    else:
        print("⚠ Invalid choice. Please select 1-6.")
