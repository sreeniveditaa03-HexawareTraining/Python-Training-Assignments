from abc import ABC, abstractmethod
from enum import Enum


class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"


class Vehicle(ABC):
    def __init__(self, reg_no, mileage):
        self.__reg_no = reg_no
        self.__mileage = mileage

    @property
    def reg_no(self):
        return self.__reg_no

    @reg_no.setter
    def reg_no(self, value):
        if not value:
            raise ValueError("Registration number cannot be empty")
        self.__reg_no = value

    @property
    def mileage(self):
        return self.__mileage

    @mileage.setter
    def mileage(self, value):
        if value < 0:
            raise ValueError("Mileage cannot be negative")
        self.__mileage = value

    @abstractmethod
    def daily_rate(self):
        pass

    @abstractmethod
    def late_fee(self, days):
        pass


class Car(Vehicle):
    def daily_rate(self):
        return 2000

    def late_fee(self, days):
        return days * 500


class Bike(Vehicle):
    def daily_rate(self):
        return 500

    def late_fee(self, days):
        return days * 100


class Van(Vehicle):
    def daily_rate(self):
        return 3000

    def late_fee(self, days):
        return days * 700


class Customer:
    def __init__(self, name, customer_id):
        self.name = name
        self.customer_id = customer_id


# Rental composes Vehicle and Customer
class Rental:
    def __init__(self, vehicle, customer, days, late_days=0):
        self.vehicle = vehicle
        self.customer = customer
        self.days = days
        self.late_days = late_days

    def calculate_amount(self):
        return (self.vehicle.daily_rate() * self.days +
                self.vehicle.late_fee(self.late_days))


# Separate billing responsibility
class BillingService:
    def total_revenue(self, rentals):
        total = 0
        for rental in rentals:
            total += rental.calculate_amount()
        return total


# Separate printing responsibility
class RentalPrinter:
    def display(self, rentals):
        for rental in rentals:
            print(
                rental.customer.name,
                rental.vehicle.reg_no,
                "Amount:", rental.calculate_amount()
            )


# Creating customers
c1 = Customer("Arun", 101)
c2 = Customer("Priya", 102)
c3 = Customer("Kumar", 103)

# Creating vehicles
v1 = Car("TN01AB1234", 15000)
v2 = Bike("TN02CD5678", 10000)
v3 = Van("TN03EF9012", 20000)

# Creating rentals
rentals = [
    Rental(v1, c1, 3, 1),
    Rental(v2, c2, 2, 0),
    Rental(v3, c3, 4, 2)
]

# Display rental details
print("VEHICLE RENTAL DETAILS")
printer = RentalPrinter()
printer.display(rentals)

# Calculate total revenue
billing = BillingService()
print("\nTotal Revenue:", billing.total_revenue(rentals))
