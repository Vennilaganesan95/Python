# Custom exception for duplicate products
class ProductExistsError(Exception):
    def __init__(self, product_name):
        super().__init__(f"Product '{product_name}' already exists in the cart.")

# Function to calculate shopping cart total
def shopping_cart_calculator():
    cart = {}
    while True:
        try:
            product_name = input("Enter product name (or 'done' to finish): ")
            if product_name.lower() == "done":
                break

            if product_name in cart:
                raise ProductExistsError(product_name)

            price_input = input(f"Enter price for '{product_name}': ")
            try:
                price = float(price_input)
                if price < 0:
                    raise ValueError("Price cannot be negative.")
            except ValueError as ve:
                raise ValueError(f"Invalid price entry: {ve}")

            cart[product_name] = price

        except ProductExistsError as pe:
            print(f"Error: {pe}")
        except ValueError as ve:
            print(f"Error: {ve}")

        finally:
            total = sum(cart.values())
            print(f"Current total: ${total:.2f}")

    print("\nFinal Cart Summary:")
    for product, price in cart.items():
        print(f"  {product}: ${price:.2f}")
    print(f"Total price: ${sum(cart.values()):.2f}")

# Run the shopping cart calculator
if __name__ == "__main__":
    shopping_cart_calculator()
