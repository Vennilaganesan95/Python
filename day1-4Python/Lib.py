# Library Book Entry System

# Input book details
title = input("Enter book title: ")
author = input("Enter author name: ")
price = float(input("Enter price of the book: "))
year = int(input("Enter publication year: "))

# Print confirmation with data types
print("\nBook Entry Confirmation:")
print(f"Title  : {title} (Type: {type(title)})")
print(f"Author : {author} (Type: {type(author)})")
print(f"Price  : {price} (Type: {type(price)})")
print(f"Year   : {year} (Type: {type(year)})")

print(f"\nBook '{title}' by {author} added successfully!")
