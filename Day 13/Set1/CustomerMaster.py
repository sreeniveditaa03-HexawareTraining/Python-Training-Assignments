
from dataclasses import dataclass
from typing import NamedTuple, Protocol
import sys
import re

# 1. Customer class with dunder methods

class Customer:
    def __init__(self, name, email, phone):
        self.name = name.strip()
        self.email = email.strip().lower()
        self.phone = phone

    def __eq__(self, other):
        return isinstance(other, Customer) and self.email == other.email

    def __hash__(self):
        return hash(self.email)

    def __repr__(self):
        return f"Customer({self.name!r}, {self.email!r})"

    def __str__(self):
        return f"{self.name} - {self.email}"

    # 5. Class method
    @classmethod
    def from_csv_line(cls, line):
        name, email, phone = line.split(",")
        return cls(name, email, phone)

    # Static method
    @staticmethod
    def validate_email(email):
        return bool(re.fullmatch(r"[\w.-]+@[\w.-]+\.\w+", email))


c1 = Customer("Asha", "ASHA@gmail.com", "9876543210")
c2 = Customer("Asha", "asha@gmail.com", "9876543210")
c3 = Customer("Ravi", "ravi@gmail.com", "9876543211")

customers = {c1, c2, c3}

print("Unique Customers:")
for c in customers:
    print(c)

print("Duplicates removed:", 3 - len(customers))


# 2. Frozen dataclass and NamedTuple

@dataclass(frozen=True)
class CustomerData:
    name: str
    email: str


class CustomerTuple(NamedTuple):
    name: str
    email: str


d = CustomerData("Asha", "asha@gmail.com")
t = CustomerTuple("Asha", "asha@gmail.com")

print("\nDataclass:", d)
print("NamedTuple:", t)
print("Dataclass size:", sys.getsizeof(d))
print("NamedTuple size:", sys.getsizeof(t))

try:
    d.name = "Ravi"
except Exception as e:
    print("Dataclass:", type(e).__name__)

try:
    t.name = "Ravi"
except Exception as e:
    print("NamedTuple:", type(e).__name__)


# 3. String handling

name = "  ASHA DEVI  "
cleaned = name.strip().title()
first, last = cleaned.split()

phone = "9876543210"
masked = "*" * 6 + phone[-4:]

print("\nCleaned name:", cleaned)
print("First name:", first)
print("Last name:", last)
print("Masked phone:", masked)

original = "hello"
changed = original.upper()

print("Original:", original)
print("Changed:", changed)
print("Original ID:", id(original))
print("Changed ID:", id(changed))

a = sys.intern("python")
b = sys.intern("python")
print("Interned strings:", a is b)


# 4. Protocol and Notifiers

class Notifier(Protocol):
    def send(self, message):
        ...


class EmailNotifier:
    def send(self, message):
        print("Email:", message)


class SmsNotifier:
    def send(self, message):
        print("SMS:", message)


def notify_user(notifier: Notifier, message):
    notifier.send(message)


notify_user(EmailNotifier(), "Welcome!")
notify_user(SmsNotifier(), "Account activated!")


# 5. Classmethod and staticmethod

customer = Customer.from_csv_line(
    "Priya,priya@gmail.com,9876543212"
)

print("\nCSV Customer:", customer)
print("Valid email:", Customer.validate_email("test@gmail.com"))
print("Invalid email:", Customer.validate_email("abc"))
