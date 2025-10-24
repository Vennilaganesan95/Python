import random

# Step 1: Computer selects a random number from 1 to 100
secret_number = random.randint(1, 100)

# Step 2: Counter for attempts
attempts = 0

# Step 3: User keeps guessing
while True:
    try:
        guess = int(input("Guess the number (1-100): "))
        attempts += 1
        
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.\n")
            continue  # Skip to next iteration if guess is out of range

        if guess == secret_number:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            break  # Exit the loop on correct guess
        elif guess < secret_number:
            print("Too low. Try again.\n")
        else:
            print("Too high. Try again.\n")
    
    except ValueError:
        print("Invalid input. Please enter a number.\n")
else:
    # This block runs only if the loop ends normally (not by break)
    print("Game over.")
