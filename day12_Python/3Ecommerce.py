# E-commerce Cart System

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"Product({self.name}, ${self.price:.2f})"


class Cart:
    def __init__(self):
        self.items = []

    # Add product to cart using + operator
    def __add__(self, product):
        if isinstance(product, Product):
            self.items.append(product)
        else:
            print("Only Product instances can be added.")
        return self  # to allow chaining

    # Get item using index
    def __getitem__(self, index):
        return self.items[index]

    # Check if product is in cart
    def __contains__(self, product):
        return product in self.items

    # Remove item from cart
    def remove(self, product):
        if product in self.items:
            self.items.remove(product)
            print(f"{product.name} removed from cart.")
        else:
            print(f"{product.name} not found in cart.")

    # Calculate total
    def total(self):
        return sum(item.price for item in self.items)

    # Apply discount
    def apply_discount(self, discount_percent):
        total_price = self.total()
        discount_amount = total_price * (discount_percent / 100)
        return total_price - discount_amount

    # Static method for tax calculation
    @staticmethod
    def calculate_tax(amount, tax_percent=5):
        return amount + (amount * tax_percent / 100)


class User:
    def __init__(self, username):
        self.username = username
        self.cart = Cart()  # Composition

    def __repr__(self):
        return f"User({self.username})"


class Order:
    order_counter = 1

    def __init__(self, user):
        self.user = user
        self.items = user.cart.items.copy()
        self.order_id = Order.order_counter
        Order.order_counter += 1

    def summary(self):
        print(f"Order ID: {self.order_id}")
        print(f"User: {self.user.username}")
        for item in self.items:
            print(f"- {item.name}: ${item.price:.2f}")
        total = sum(item.price for item in self.items)
        print(f"Total: ${total:.2f}")


# ===== Example Usage =====

# Create Products
p1 = Product("Laptop", 1200)
p2 = Product("Mouse", 40)
p3 = Product("Keyboard", 60)

# Create User
user1 = User("vennila")

# Add products to cart using __add__
user1.cart + p1 + p2 + p3

# Remove a product
user1.cart.remove(p2)

# Check if a product is in cart
print(p1 in user1.cart)  # True
print(p2 in user1.cart)  # False

# Access product by index
print(user1.cart[0])  # Product(Laptop, $1200.00)

# Calculate total and apply discount
total = user1.cart.total()
print(f"Total: ${total:.2f}")
total_after_discount = user1.cart.apply_discount(10)
print(f"Total after 10% discount: ${total_after_discount:.2f}")

# Calculate tax
total_with_tax = Cart.calculate_tax(total_after_discount, 5)
print(f"Total after 5% tax: ${total_with_tax:.2f}")

# Create Order
order1 = Order(user1)
order1.summary()
