# ===== Vehicle Rental System =====

from datetime import datetime, timedelta

# ===== Base Class =====
class Vehicle:
    def __init__(self, vehicle_id, brand, model):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.model = model
        self.is_rented = False

    def calculate_rent(self, days):
        """Polymorphism: to be overridden in subclasses"""
        raise NotImplementedError("Subclasses must implement this method")

    def __repr__(self):
        status = "Rented" if self.is_rented else "Available"
        return f"{self.brand} {self.model} ({status})"


# ===== Bike Class =====
class Bike(Vehicle):
    DAILY_RATE = 20  # $20 per day

    def calculate_rent(self, days):
        return self.DAILY_RATE * days


# ===== Car Class =====
class Car(Vehicle):
    DAILY_RATE = 50  # $50 per day

    def calculate_rent(self, days):
        return self.DAILY_RATE * days


# ===== Customer Class =====
class Customer:
    def __init__(self, name):
        self.name = name
        self.rented_vehicles = []

    def rent_vehicle(self, vehicle, days):
        if vehicle.is_rented:
            print(f"{vehicle.brand} {vehicle.model} is already rented!")
            return
        vehicle.is_rented = True
        self.rented_vehicles.append(vehicle)
        rent_amount = vehicle.calculate_rent(days)
        print(f"{self.name} rented {vehicle.brand} {vehicle.model} for {days} days. Total: ${rent_amount}")
        return rent_amount

    def return_vehicle(self, vehicle):
        if vehicle in self.rented_vehicles:
            vehicle.is_rented = False
            self.rented_vehicles.remove(vehicle)
            print(f"{self.name} returned {vehicle.brand} {vehicle.model}")
        else:
            print(f"{vehicle.brand} {vehicle.model} was not rented by {self.name}")


# ===== Rental Class =====
class Rental:
    all_vehicles = []

    @classmethod
    def add_vehicle(cls, vehicle):
        cls.all_vehicles.append(vehicle)

    @classmethod
    def available_vehicles(cls):
        return [v for v in cls.all_vehicles if not v.is_rented]

    @staticmethod
    def calculate_total_rent(vehicle, days):
        return vehicle.calculate_rent(days)


# ===== Example Usage =====

# Create Vehicles
bike1 = Bike(1, "Yamaha", "R15")
car1 = Car(2, "Toyota", "Corolla")

# Add to Rental system
Rental.add_vehicle(bike1)
Rental.add_vehicle(car1)

# Show available vehicles
print("Available Vehicles:", Rental.available_vehicles())

# Create Customer
cust1 = Customer("Vennila")

# Rent a bike for 3 days
cust1.rent_vehicle(bike1, 3)

# Rent a car for 2 days
cust1.rent_vehicle(car1, 2)

# Show available vehicles after renting
print("Available Vehicles:", Rental.available_vehicles())

# Return bike
cust1.return_vehicle(bike1)

# Show available vehicles after return
print("Available Vehicles:", Rental.available_vehicles())
