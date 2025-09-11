# Shopping Cart System

cart = []  # main shopping cart list

while True:
    print("\n--- Shopping Cart Menu ---")
    print("1. Add Product")
    print("2. Remove Product")
    print("3. View Cart")
    print("4. Search Product")
    print("5. Clear Cart")
    print("6. Copy Cart")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":  # Add product
        product = input("Enter product name: ")
        cart.append(product)
        print(f"✅ '{product}' added to cart.")

    elif choice == "2":  # Remove product
        if cart:
            for i, item in enumerate(cart, start=1):
                print(f"{i}. {item}")
            try:
                index = int(input("Enter product number to remove: ")) - 1
                removed_item = cart.pop(index)  # pop() by index
                print(f"🗑 '{removed_item}' removed from cart.")
            except (ValueError, IndexError):
                print("⚠ Invalid choice.")
        else:
            print("🛒 Cart is empty.")

    elif choice == "3":  # View cart
        if cart:
            print("\n🛍 Your Shopping Cart:")
            for i, item in enumerate(cart, start=1):
                print(f"{i}. {item}")
            print(f"📦 Total items: {len(cart)}")
        else:
            print("🛒 Cart is empty.")

    elif choice == "4":  # Search product
        search_item = input("Enter product to search: ")
        if search_item in cart:
            print(f"🔍 '{search_item}' is in your cart.")
        else:
            print(f"❌ '{search_item}' not found in cart.")

    elif choice == "5":  # Clear cart
        cart.clear()
        print("🗑 Cart cleared.")

    elif choice == "6":  # Copy cart
        copied_cart = cart.copy()
        print("📋 Cart copied successfully.")
        print(f"Copied Cart: {copied_cart}")

    elif choice == "7":  # Exit
        print("👋 Exiting Shopping Cart System.")
        break

    else:
        print("⚠ Invalid choice. Please select between 1-7.")
