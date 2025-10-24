scores = []

while True:
    entry = input("Enter student score (or type 'done' to finish): ")
    
    if entry.lower() == "done":
        break

    try:
        score = float(entry)
        
        if score < 0 or score > 100:
            print("⚠️ Score must be between 0 and 100.\n")
            continue

        scores.append(score)
    
    except ValueError:
        print("❌ Invalid input. Please enter a numeric score.\n")
        continue

# After the loop ends
if scores:
    average = sum(scores) / len(scores)
    minimum = min(scores)
    maximum = max(scores)
    
    print("\n📊 Score Summary:")
    print(f"Total Students: {len(scores)}")
    print(f"Average Score : {average:.2f}")
    print(f"Minimum Score : {minimum}")
    print(f"Maximum Score : {maximum}")
else:
    print("\nNo valid scores were entered.")
