# Email Categorization Tool

# Step 1: Sample email contents
emails = [
    "Meeting notes for #ProjectX and #TeamUpdate",
    "Reminder for #ProjectX deadline",
    "New tasks assigned for #Marketing and #TeamUpdate",
    "General discussion about #HR and #Marketing"
]

# Step 2: Extract unique hashtags using set comprehension
# Split each email into words, pick ones starting with '#'
tags = {word for email in emails for word in email.split() if word.startswith("#")}

# Step 3: Display tags as a single string using join()
tags_string = ", ".join(tags)

print("Unique Tags Found:")
print(tags_string)
