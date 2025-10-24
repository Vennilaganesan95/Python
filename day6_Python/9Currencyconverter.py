# Function to convert currencies
def currency_converter(amounts, from_currency, to_currency, **rates):
    """
    amounts: list of values to convert
    from_currency: currency code of the original amounts
    to_currency: currency code to convert into
    rates: keyword arguments like USD=1, EUR=0.92, INR=83.12
    """

    # Nested function for applying exchange fee
    def apply_fee(converted_amount):
        fee_percent = rates.get("fee", 0)  # default no fee
        return converted_amount - (converted_amount * fee_percent / 100)

    # Check if both currencies exist in rates
    if from_currency not in rates or to_currency not in rates:
        return f"Error: Missing exchange rate for {from_currency} or {to_currency}"

    # Conversion rate calculation
    base_rate = rates[to_currency] / rates[from_currency]

    # Convert using lambda + map()
    converted_list = list(map(lambda amt: apply_fee(amt * base_rate), amounts))

    # Formatting results
    formatted_results = [f"{amt:.2f} {to_currency}" for amt in converted_list]

    return formatted_results


# Example usage
converted = currency_converter(
    [100, 250, 500],  # amounts
    "USD", "EUR",
    USD=1, EUR=0.92, INR=83.12,
    fee=2  # optional exchange fee %
)

print("\nConverted Amounts:", converted)
