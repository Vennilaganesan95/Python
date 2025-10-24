# Recipe Ingredient Matcher

# Step 1: Set of ingredients available at home
available_ingredients = {"eggs", "milk", "flour", "sugar", "butter", "salt"}

# Step 2: Set of required ingredients for a recipe
required_ingredients = {"eggs", "milk", "flour", "baking powder", "sugar"}

print("Available Ingredients:", available_ingredients)
print("Required Ingredients:", required_ingredients)

# Step 3: Check if all required ingredients are available using issuperset()
if available_ingredients.issuperset(required_ingredients):
    print("\nYou have all the ingredients needed for the recipe!")
else:
    # Step 4: Suggest missing items using difference()
    missing_items = required_ingredients.difference(available_ingredients)
    print("\nYou are missing the following ingredients:", missing_items)

# Optional: Check if a specific ingredient is available
ingredient_to_check = "butter"
if ingredient_to_check in available_ingredients:
    print(f"\n{ingredient_to_check} is available at home.")
else:
    print(f"\n{ingredient_to_check} is NOT available at home.")
