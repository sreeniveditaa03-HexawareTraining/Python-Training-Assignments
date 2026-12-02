from abc import ABC, abstractmethod
from enum import Enum

class PolicyStatus(Enum):
    DRAFT = "Draft"
    ACTIVE = "Active"
    LAPSED = "Lapsed"
    CANCELLED = "Cancelled"


class Policy(ABC):
    def __init__(self, policy_no, status):
        self._policy_no = policy_no
        self.status = status

    @property
    def policy_no(self):
        return self._policy_no

    @policy_no.setter
    def policy_no(self, value):
        if not value:
            raise ValueError("Policy number cannot be empty")
        self._policy_no = value

    @abstractmethod
    def calculate_premium(self):
        pass


class MotorPolicy(Policy):
    def calculate_premium(self):
        return 5000


class HealthPolicy(Policy):
    def calculate_premium(self):
        return 3000


class TravelPolicy(Policy):
    def calculate_premium(self):
        return 2000


# New policy added without modifying existing classes
class HomePolicy(Policy):
    def calculate_premium(self):
        return 4000


# Creating 8 policies
policies = [
    MotorPolicy("M101", PolicyStatus.ACTIVE),
    MotorPolicy("M102", PolicyStatus.ACTIVE),
    HealthPolicy("H101", PolicyStatus.ACTIVE),
    HealthPolicy("H102", PolicyStatus.LAPSED),
    TravelPolicy("T101", PolicyStatus.ACTIVE),
    TravelPolicy("T102", PolicyStatus.DRAFT),
    MotorPolicy("M103", PolicyStatus.CANCELLED),
    HomePolicy("HM101", PolicyStatus.ACTIVE)
]

# Polymorphic reporting
print("INSURANCE POLICY REPORT")
for policy in policies:
    print(policy.policy_no, policy.status.value,
          "Premium:", policy.calculate_premium())


# Nested list of monthly collections by region
collections = [
    [1000, 2000, 3000],
    [1500, 2500, 3500],
    [2000, 3000, 4000]
]

print("\nREGION-WISE TOTALS")

for i, row in enumerate(collections):
    print("Region", i + 1, "Total:", sum(row))

print("\nMONTH-WISE TOTALS")

for col in range(len(collections[0])):
    total = sum(row[col] for row in collections)
    print("Month", col + 1, "Total:", total)
