# Function to generate invoice
def generate_invoice(*items, **tax_info):
    """
    *items: tuples in the form (name, quantity, price_per_unit)
    **tax_info: can include tax_rate=..., discount=...
    """

    # Nested functions for calculations
    def calculate_subtotal():
        return sum(qty * price for _, qty, price in items)

    def calculate_tax(subtotal):
        tax_rate = tax_info.get("tax_rate", 0)
        return subtotal * (tax_rate / 100)

    # Apply discount using lambda + map()
    discount_rate = tax_info.get("discount", 0)
    apply_discount = lambda price: price - (price * discount_rate / 100)

    # Adjust prices if discount is applied
    discounted_items = list(
        map(lambda item: (item[0], item[1], apply_discount(item[2])), items)
    )

    # Recalculate subtotal after discount
    subtotal = sum(qty * price for _, qty, price in discounted_items)
    tax = calculate_tax(subtotal)
    total = subtotal + tax

    # Build formatted invoice
    invoice_str = "\n===== INVOICE =====\n"
    for name, qty, price in discounted_items:
        invoice_str += f"{name:<15} x{qty:<3} @ ${price:.2f} = ${qty*price:.2f}\n"
    invoice_str += f"-----------------------------\n"
    invoice_str += f"Subtotal: ${subtotal:.2f}\n"
    invoice_str += f"Tax ({tax_info.get('tax_rate',0)}%): ${tax:.2f}\n"
    invoice_str += f"Total:    ${total:.2f}\n"
    invoice_str += "=============================\n"

    return invoice_str, subtotal, total


# Example usage
invoice_text, sub, tot = generate_invoice(
    ("Laptop", 1, 750),
    ("Mouse", 2, 25),
    ("Keyboard", 1, 40),
    tax_rate=5,
    discount=10
)

print(invoice_text)
