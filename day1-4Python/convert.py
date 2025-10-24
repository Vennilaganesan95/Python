# Currency Converter: INR to USD

# Take amount in INR from user and convert to float
inr = float(input("Enter amount in INR: "))

# Fixed exchange rate (example: 1 USD = 83.2 INR)
exchange_rate = 83.2

# Convert INR to USD
usd = inr / exchange_rate

# Display variable types
print("\nData types of variables:")
print(f"INR amount: {type(inr)}")
print(f"Exchange rate: {type(exchange_rate)}")
print(f"USD amount: {type(usd)}")

# Show result using f-string
print(f"\n₹{inr:.2f} INR is equal to ${usd:.2f} USD at an exchange rate of 1 USD = ₹{exchange_rate}")
