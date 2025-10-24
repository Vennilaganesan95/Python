from datetime import datetime

# Custom exception for overbooking
class OverBookingError(Exception):
    def __init__(self, guests, rooms):
        super().__init__(f"Cannot book {guests} guests. Only {rooms} rooms available.")

# Function to log booking errors
def log_booking_error(error):
    with open("booking_errors.log", "a") as f:
        f.write(f"{type(error).__name__}: {error}\n")

# Function to validate date format
def validate_date(date_str):
    try:
        booking_date = datetime.strptime(date_str, "%Y-%m-%d")  # expects YYYY-MM-DD
        assert booking_date >= datetime.now(), "Booking date cannot be in the past."
        return booking_date
    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD.")
    except AssertionError as ae:
        raise AssertionError(ae)

# Hotel booking function
def hotel_booking_system():
    total_rooms = 5  # example total rooms

    try:
        name = input("Enter your name: ")
        date_input = input("Enter booking date (YYYY-MM-DD): ")
        guests_input = input("Enter number of guests: ")

        # Validate date
        booking_date = validate_date(date_input)

        # Validate guests input
        try:
            guests = int(guests_input)
            if guests <= 0:
                raise ValueError("Number of guests must be positive.")
        except ValueError as ve:
            raise ValueError(f"Invalid guest input: {ve}")

        # Check room availability
        if guests > total_rooms:
            raise OverBookingError(guests, total_rooms)

    except ValueError as ve:
        print(f"Error: {ve}")
        log_booking_error(ve)
    except AssertionError as ae:
        print(f"Error: {ae}")
        log_booking_error(ae)
    except OverBookingError as obe:
        print(f"Error: {obe}")
        log_booking_error(obe)
    else:
        print(f"Booking confirmed for {name} on {booking_date.date()} for {guests} guests.")
    finally:
        print("Booking attempt completed.")

# Run the hotel booking system
if __name__ == "__main__":
    hotel_booking_system()
