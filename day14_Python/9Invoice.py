# ===== Auto-Generated Invoice Generator =====

import os
from datetime import datetime

# Directory to store invoices
INVOICE_DIR = "invoices"
if not os.path.exists(INVOICE_DIR):
    os.makedirs(INVOICE_DIR)

# ===== Functions =====

invoice_counter = 1  # Simple invoice ID counter

def generate_invoice(customer_name, items):
    """
    Generate a formatted invoice.
    items: list of tuples (item_name, quantity, price_per_unit)
    """
    global invoice_counter
    invoice_id = invoice_counter
    invoice_file = os.path.join(INVOICE_DIR, f"invoice_{invoice_id}.txt")
    invoice_counter += 1

    total_amount = sum(qty * price for _, qty, price in items)
    date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(invoice_file, "w") as f:
            f.write(f"Invoice ID: {invoice_id}\n")
            f.write(f"Date: {date_time}\n")
            f.write(f"Customer: {customer_name}\n")
            f.write("-" * 40 + "\n")
            f.write(f"{'Item':20}{'Qty':5}{'Price':10}{'Total':10}\n")
            f.write("-" * 40 + "\n")
            for item_name, qty, price in items:
                line_total = qty * price
                f.write(f"{item_name:20}{qty:<5}{price:<10}{line_total:<10}\n")
            f.write("-" * 40 + "\n")
            f.write(f"{'Total Amount':35}{total_amount:<10}\n")
        print(f"Invoice saved as {invoice_file}")
    except Exception as e:
        print(f"Error generating invoice: {e}")


# ===== Example Usage =====

order_items = [
    ("Burger", 2, 5.0),
    ("Fries", 1, 2.5),
    ("Coke", 3, 1.5)
]

generate_invoice("Alex", order_items)
generate_invoice("Liam", [("Pizza", 1, 8.0), ("Soda", 2, 1.5)])
