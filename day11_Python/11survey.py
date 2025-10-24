# Survey Response Filter

# Step 1: Store each response ID in a set
responses = {"R101", "R102", "R103", "R104"}
removed_responses = set()  # To track removed ones

print("Initial Responses:", responses)

# Step 2: Add new responses with update()
responses.update({"R105", "R106"})
print("\nAfter adding new responses:", responses)

# Step 3: Remove invalid responses with remove()
invalid_response = "R102"
if invalid_response in responses:
    responses.remove(invalid_response)
    removed_responses.add(invalid_response)
print("\nAfter removing invalid response with remove():", responses)

# Step 4: Remove invalid responses with discard() (no error if missing)
invalid_response2 = "R200"  # Not in the set
responses.discard(invalid_response2)  # Won't cause an error
removed_responses.add(invalid_response2)
print("After discarding invalid response (no error):", responses)

# Step 5: Use pop() to test random removal
random_removed = responses.pop()  # Removes and returns a random element
removed_responses.add(random_removed)
print("\nAfter pop() removal:", responses)
print("Randomly removed:", random_removed)

# Final tracking
print("\nRemoved Responses:", removed_responses)
print("Final Valid Responses:", responses)
