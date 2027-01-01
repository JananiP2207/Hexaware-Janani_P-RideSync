
from enum import Enum
from abc import ABC, abstractmethod


# ==================================================
# TASK 1: VehicleType ENUM AND ABSTRACT VEHICLE CLASS
# ==================================================

class VehicleType(Enum):
    CAR = "Car"
    BIKE = "Bike"
    VAN = "Van"


class Vehicle(ABC):

    def __init__(self, registration_number, mileage, vehicle_type):
        self.registration_number = registration_number
        self.mileage = mileage
        self.vehicle_type = vehicle_type

    # Encapsulation using properties
    @property
    def registration_number(self):
        return self.__registration_number

    @registration_number.setter
    def registration_number(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Registration number cannot be empty.")
        self.__registration_number = value

    @property
    def mileage(self):
        return self.__mileage

    @mileage.setter
    def mileage(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Mileage cannot be negative.")
        self.__mileage = value

    @abstractmethod
    def daily_rate(self):
        pass

    @abstractmethod
    def late_fee(self, days):
        pass


# ==================================================
# TASK 2: CAR, BIKE AND VAN SUBCLASSES
# ==================================================

class Car(Vehicle):

    def __init__(self, registration_number, mileage):
        super().__init__(registration_number, mileage, VehicleType.CAR)

    def daily_rate(self):
        return 2000

    def late_fee(self, days):
        return days * 500


class Bike(Vehicle):

    def __init__(self, registration_number, mileage):
        super().__init__(registration_number, mileage, VehicleType.BIKE)

    def daily_rate(self):
        return 500

    def late_fee(self, days):
        return days * 100


class Van(Vehicle):

    def __init__(self, registration_number, mileage):
        super().__init__(registration_number, mileage, VehicleType.VAN)

    def daily_rate(self):
        return 3000

    def late_fee(self, days):
        return days * 700


# ==================================================
# TASK 3: RENTAL CLASS USING COMPOSITION
# ==================================================

class Customer:

    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name


class Rental:

    def __init__(self, vehicle, customer, days, late_days=0):
        self.vehicle = vehicle
        self.customer = customer
        self.days = days
        self.late_days = late_days

    def calculate_amount(self):
        rental_amount = self.vehicle.daily_rate() * self.days
        late_amount = self.vehicle.late_fee(self.late_days)

        return rental_amount + late_amount


# ==================================================
# TASK 4: STORE RENTALS AND CALCULATE TOTAL REVENUE
# ==================================================

customer1 = Customer("C101", "Arun")
customer2 = Customer("C102", "Bala")
customer3 = Customer("C103", "Charan")

car1 = Car("TN01AB1234", 15000)
bike1 = Bike("TN02CD5678", 8000)
van1 = Van("TN03EF9012", 25000)

rentals = [
    Rental(car1, customer1, 3, 1),
    Rental(bike1, customer2, 5, 2),
    Rental(van1, customer3, 2, 1)
]

print("\n========== VEHICLE RENTAL REPORT ==========")

total_revenue = 0

for rental in rentals:
    amount = rental.calculate_amount()
    total_revenue += amount

    print(
        f"Customer: {rental.customer.name} | "
        f"Vehicle: {rental.vehicle.vehicle_type.value} | "
        f"Registration: {rental.vehicle.registration_number} | "
        f"Days: {rental.days} | "
        f"Amount: Rs. {amount:.2f}"
    )

print("-------------------------------------------")
print(f"Total Revenue: Rs. {total_revenue:.2f}")


# ==================================================
# TASK 5: REFACTOR GOD CLASS INTO SEPARATE CLASSES
# ==================================================

# Rental class handles rental calculations.
# Billing class handles billing.
# Report class handles printing.
class Billing:

    def generate_bill(self, rental):
        return rental.calculate_amount()


class Report:

    def print_bill(self, rental, bill_amount):
        print("\n========== CUSTOMER BILL ==========")
        print(f"Customer Name: {rental.customer.name}")
        print(f"Vehicle Type: {rental.vehicle.vehicle_type.value}")
        print(f"Registration: {rental.vehicle.registration_number}")
        print(f"Rental Days: {rental.days}")
        print(f"Total Bill: Rs. {bill_amount:.2f}")


# Demonstrating separated responsibilities
billing = Billing()
report = Report()

bill_amount = billing.generate_bill(rentals[0])
report.print_bill(rentals[0], bill_amount)


# Validation test
print("\n========== VALIDATION TEST ==========")

try:
    car1.mileage = -100
except ValueError as error:
    print("Validation Error:", error)
