# Initialize empty lists to store student names and their scores
names = []
scores = []

# Collect names and scores for 5 students using a for loop
for i in range(5):
    name = input(f"Enter name of student {i+1}: ")
    while True:
        try:
            score = float(input(f"Enter score of {name}: "))
            break
        except ValueError:
            print("Invalid input! Please enter a valid number for the score.")
    names.append(name)
    scores.append(score)

print("\nStudent List with Index and Scores:")
# Use enumerate to show index + value
for index, (name, score) in enumerate(zip(names, scores), start=1):
    print(f"{index}. {name}: {score}")

# Combine names and scores using zip
combined = list(zip(names, scores))

# Sort by score in descending order for ranking
sorted_combined = sorted(combined, key=lambda x: x[1], reverse=True)

print("\nStudent Ranks based on Scores:")
# Print ranks
rank = 1
for name, score in sorted_combined:
    print(f"Rank {rank}: {name} with score {score}")
    rank += 1

# Calculate average score using loop-based summing
total_score = 0
for score in scores:
    total_score += score
average_score = total_score / len(scores)

print(f"\nAverage Score of the class: {average_score:.2f}")
