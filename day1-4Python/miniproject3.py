"""
Daily Motivation CLI App
"""

import random  # To pick a random quote
from datetime import datetime  # To print today's date

# --------------------------
# Step 1: Store motivational quotes
# --------------------------
quote1 = "Believe you can and you're halfway there."
quote2 = "Push yourself, because no one else is going to do it for you."
quote3 = "Success doesn’t just find you. You have to go out and get it."
quote4 = "The harder you work for something, the greater you’ll feel when you achieve it."
quote5 = "Don’t watch the clock; do what it does. Keep going."

# --------------------------
# Step 2: Put quotes into a list for random selection
# --------------------------
quotes = [quote1, quote2, quote3, quote4, quote5]

# --------------------------
# Step 3: Select one quote randomly
# --------------------------
today_quote = random.choice(quotes)

# --------------------------
# Step 4: Print current date (bonus)
# --------------------------
current_date = datetime.now().strftime("%A, %B %d, %Y")
print("📅 Today is:", current_date, sep=" ", end="\n\n")  # sep & end used

# --------------------------
# Step 5: Print the motivational quote
# --------------------------
print("💡 Your Daily Motivation:\n")
print("👉", today_quote)
