# Restaurant Menu - Printed in CLI with alignment and borders

# Top border
print("*" * 60)
print("*{:^58}*".format("Welcome to Spice Garden Restaurant"))
print("*" * 60)

# Header row
print("| {:<20} | {:<8} | {:<25} |".format("Dish", "Price", "Description"))
print("|" + "-" * 20 + "|" + "-" * 9 + "|" + "-" * 26 + "|")

# Menu items
print("| {:<20} | {:<8} | {:<25} |".format("Paneer Butter Masala", "4.50 OMR", "Rich, creamy tomato gravy"))
print("| {:<20} | {:<8} | {:<25} |".format("Chicken Biryani", "5.00 OMR", "Fragrant rice with spices"))
print("| {:<20} | {:<8} | {:<25} |".format("Masala Dosa", "2.00 OMR", "Crispy crepe with potato"))
print("| {:<20} | {:<8} | {:<25} |".format("Tandoori Roti", "0.50 OMR", "Whole wheat clay-baked bread"))
print("| {:<20} | {:<8} | {:<25} |".format("Gulab Jamun", "1.50 OMR", "Sweet milk dumplings"))

# Bottom border
print("*" * 60)

# Footer
print("Thank you for visiting Spice Garden Restaurant!")

