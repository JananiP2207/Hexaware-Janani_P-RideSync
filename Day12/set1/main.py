
from enum import Enum
from abc import ABC, abstractmethod
print("--------------------------")

# Task 1: Create PolicyStatus enum
class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"
print("--------------------------")

# Task 2: Abstract base class
class Policy(ABC):

    def __init__(self, policy_number, status):
        self.policy_number = policy_number
        self.status = status

    # Encapsulation and validation
    @property
    def policy_number(self):
        return self.__policy_number

    @policy_number.setter
    def policy_number(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Policy number cannot be empty.")

        self.__policy_number = value

    @abstractmethod
    def calculate_premium(self):
        pass

# Concrete subclass 1
class MotorPolicy(Policy):

    def calculate_premium(self):
        return 5000

# Concrete subclass 2
class HealthPolicy(Policy):

    def calculate_premium(self):
        return 8000

# Concrete subclass 3
class TravelPolicy(Policy):

    def calculate_premium(self):
        return 3000
print("--------------------------")

# Task 3: Create 8 policies
policies = [
    MotorPolicy("MOT101", PolicyStatus.ACTIVE),
    HealthPolicy("HEA102", PolicyStatus.ACTIVE),
    TravelPolicy("TRA103", PolicyStatus.DRAFT),
    MotorPolicy("MOT104", PolicyStatus.LAPSED),
    HealthPolicy("HEA105", PolicyStatus.ACTIVE),
    TravelPolicy("TRA106", PolicyStatus.ACTIVE),
    MotorPolicy("MOT107", PolicyStatus.CANCELLED),
    HealthPolicy("HEA108", PolicyStatus.ACTIVE)
]

# Runtime polymorphism using one loop
print("\n========== INSURANCE POLICY REPORT ==========")

for policy in policies:
    print(
        f"Policy: {policy.policy_number} | "
        f"Status: {policy.status.value} | "
        f"Premium: Rs. {policy.calculate_premium():.2f}"
    )
print("--------------------------")

# Task 4: 2D list of monthly premium collections
collections = [
    [5000, 6000, 7000],   # Chennai
    [4000, 4500, 5500],   # Bangalore
    [3000, 3500, 4000]    # Hyderabad
]

regions = ["Chennai", "Bangalore", "Hyderabad"]
months = ["January", "February", "March"]

print("\n========== PREMIUM COLLECTION REPORT ==========")

# Calculate row totals
for i in range(len(collections)):
    row_total = sum(collections[i])
    print(f"{regions[i]} Total: Rs. {row_total:.2f}")

# Calculate column totals
print("\nMONTH-WISE TOTALS")

for j in range(len(months)):
    column_total = 0

    for i in range(len(collections)):
        column_total += collections[i][j]

    print(f"{months[j]}: Rs. {column_total:.2f}")

# Calculate overall total
overall_total = sum(sum(row) for row in collections)

print(f"\nOverall Collection: Rs. {overall_total:.2f}")
print("--------------------------")

# Task 5: Add HomePolicy without modifying existing classes
class HomePolicy(Policy):

    def calculate_premium(self):
        return 6000

# Add new Home policy
home_policy = HomePolicy("HOM109", PolicyStatus.ACTIVE)
policies.append(home_policy)

# Updated report
print("\n========== UPDATED POLICY REPORT ==========")

for policy in policies:
    print(
        f"Policy: {policy.policy_number} | "
        f"Status: {policy.status.value} | "
        f"Premium: Rs. {policy.calculate_premium():.2f}"
    )

# Demonstrate policy number validation
print("\n========== VALIDATION TEST ==========")

try:
    home_policy.policy_number = ""
except ValueError as error:
    print(f"Validation Error: {error}")