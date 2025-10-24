# Feedback data: {customer_id: {"feedback": ..., "rating": ...}}
feedbacks = {
    101: {"feedback": "Great service", "rating": 5},
    102: {"feedback": "Poor quality", "rating": 2},
    103: {"feedback": "Good value", "rating": 4},
    104: {"feedback": "Bad experience", "rating": 1},
    105: {"feedback": "Excellent!", "rating": 5},
}

# Compute average rating using .values()
average_rating = sum(f["rating"] for f in feedbacks.values()) / len(feedbacks)
print(f"Average rating: {average_rating:.2f}")

# Count number of each feedback type (positive if rating > 3 else negative)
summary = {"positive": 0, "negative": 0}
for feedback in feedbacks.values():
    if feedback["rating"] > 3:
        summary["positive"] += 1
    else:
        summary["negative"] += 1

print(f"Feedback summary: {summary}")

# Use comprehension to extract customers with rating > 4
happy_customers = {cid: f for cid, f in feedbacks.items() if f["rating"] > 4}
print(f"Happy customers (rating > 4): {happy_customers}")
