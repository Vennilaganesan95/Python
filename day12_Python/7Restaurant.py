# ===== Restaurant Billing System =====

# ===== MenuItem Class =====
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"{self.name} (${self.price:.2f})"


# ===== Order Class =====
class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []  # Composition: Order has MenuItems

    # Add item
    def add_item(self, item):
        if isinstance(item, MenuItem):
            self.items.append(item)
            print(f"{item.name} added to order.")
        else:
            print("Only MenuItem can be added.")

    # Remove item
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            print(f"{item.name} removed from order.")
        else:
            print(f"{item.name} is not in the order.")

    # Calculate total
    def total(self):
        return sum(item.price for item in self.items)


# ===== Bill Class =====
class Bill:
    TAX_RATE = 0.05  # Class variable for global tax rate (5%)

    @staticmethod
    def calculate_total(order):
        subtotal = order.total()
        tax = subtotal * Bill.TAX_RATE
        total = subtotal + tax
        return subtotal, tax, total

    @staticmethod
    def print_bill(order):
        print(f"\nBill for {order.customer.name}")
        print("----------------------------")
        for item in order.items:
            print(f"{item.name}: ${item.price:.2f}")
        subtotal, tax, total = Bill.calculate_total(order)
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Tax ({Bill.TAX_RATE*100}%): ${tax:.2f}")
        print(f"Total: ${total:.2f}")
        print("----------------------------")


# ===== Customer Class =====
class Customer:
    def __init__(self, name):
        self.name = name

    def place_order(self):
        return Order(self)


# ===== Example Usage =====

# Create Menu Items
item1 = MenuItem("Burger", 5.0)
item2 = MenuItem("Fries", 2.5)
item3 = MenuItem("Coke", 1.5)

# Create Customer
customer1 = Customer("Alex")

# Place an order
order1 = customer1.place_order()
order1.add_item(item1)
order1.add_item(item2)
order1.add_item(item3)

# Remove an item
order1.remove_item(item2)

# Generate bill
Bill.print_bill(order1)
