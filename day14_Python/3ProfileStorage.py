# ===== JSON-Based Profile Storage App =====

import json
import os

filename = "profiles.json"

# ===== Functions =====

def load_profiles():
    """Load profiles from JSON file"""
    if not os.path.isfile(filename):
        return {}  # Return empty dict if file doesn't exist
    with open(filename, "r") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            data = {}
    return data

def save_profiles(profiles):
    """Save profiles to JSON file"""
    with open(filename, "w") as file:
        json.dump(profiles, file, indent=4)
    print("Profiles saved successfully.")

def add_profile(name, email, age, phone):
    profiles = load_profiles()
    if name in profiles:
        print(f"Profile with name '{name}' already exists. Updating existing profile.")
    profiles[name] = {"Email": email, "Age": age, "Phone": phone}
    save_profiles(profiles)
    print(f"Profile added/updated for {name}.")

def view_profiles():
    profiles = load_profiles()
    if not profiles:
        print("No profiles found.")
        return
    print("\nAll Profiles:")
    for name, info in profiles.items():
        print(f"Name: {name}")
        for key, value in info.items():
            print(f"  {key}: {value}")
        print("-" * 20)

def update_profile(name, **kwargs):
    profiles = load_profiles()
    try:
        for key, value in kwargs.items():
            if key in profiles[name]:
                profiles[name][key] = value
        save_profiles(profiles)
        print(f"Profile updated for {name}.")
    except KeyError:
        print(f"Profile with name '{name}' does not exist.")

def delete_profile(name):
    profiles = load_profiles()
    try:
        profiles.pop(name)
        save_profiles(profiles)
        print(f"Profile deleted for {name}.")
    except KeyError:
        print(f"Profile with name '{name}' does not exist.")


# ===== Example Usage =====

# Add profiles
add_profile("Alex", "alex@example.com", 25, "1234567890")
add_profile("Liam", "liam@example.com", 30, "0987654321")

# View profiles
view_profiles()

# Update profile
update_profile("Alex", Age=26, Phone="1112223333")

# Delete profile
delete_profile("Liam")

# View profiles after updates
view_profiles()
