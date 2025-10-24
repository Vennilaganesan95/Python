# Access Control List Manager

# Step 1: Maintain sets for admin, editor, and viewer roles
admin_users = {"Alice", "Bob", "Charlie"}
editor_users = {"Bob", "Charlie"}
viewer_users = {"David", "Eve"}

print("Admins:", admin_users)
print("Editors:", editor_users)
print("Viewers:", viewer_users)

# Step 2: Use issubset() to check if editor ⊆ admin
if editor_users.issubset(admin_users):
    print("\nAll editors are also admins.")
else:
    print("\nSome editors are not admins.")

# Step 3: Use issuperset() for admin access check
user_to_check = "Alice"
if admin_users.issuperset({user_to_check}):
    print(f"{user_to_check} has admin access.")
else:
    print(f"{user_to_check} does NOT have admin access.")

# Step 4: Use isdisjoint() to prevent conflicting roles
if editor_users.isdisjoint(viewer_users):
    print("\nNo user is both editor and viewer.")
else:
    print("\nConflict: Some users are both editor and viewer!")
