
import time
from typing import Final, Protocol
from io import StringIO

# 4. Tax rate constant
TAX_RATE: Final = 0.18


# 3. InvoiceLine class
class InvoiceLine:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def total(self):
        return self.quantity * self.price

    def __str__(self):
        return f"{self.name}: {self.quantity} x {self.price:.2f}"

    def __repr__(self):
        return f"InvoiceLine({self.name!r}, {self.quantity}, {self.price})"


# Invoice class
class Invoice:
    def __init__(self, customer, items):
        self.customer = customer
        self.items = items

    def total(self):
        return sum(item.total() for item in self.items)

    def __str__(self):
        return f"Invoice for {self.customer}: Rs.{self.total():,.2f}"

    def __repr__(self):
        return f"Invoice({self.customer!r}, {self.items!r})"


# 1. Create 1000 line items
items = [
    InvoiceLine(f"Product {i}", i % 5 + 1, 100 + i)
    for i in range(1, 1001)
]

# Method 1: Using +=
start = time.perf_counter()

text1 = ""
for item in items:
    text1 += str(item) + "\n"

time1 = time.perf_counter() - start


# Method 2: Using join()
start = time.perf_counter()

text2 = "\n".join(str(item) for item in items)

time2 = time.perf_counter() - start


# Method 3: Using StringIO
start = time.perf_counter()

buffer = StringIO()
for item in items:
    buffer.write(str(item) + "\n")

text3 = buffer.getvalue()

time3 = time.perf_counter() - start

print("Timing Comparison")
print("Using += :", time1)
print("Using join:", time2)
print("Using StringIO:", time3)


# 2. Invoice formatting using f-strings

invoice = Invoice("Asha", items[:3])

template = f"""
========== INVOICE ==========
Customer : {invoice.customer}
-----------------------------
{'Product'.ljust(15)} {'Qty'.rjust(5)} {'Amount'.rjust(12)}
-----------------------------
"""

for item in invoice.items:
    template += (
        f"{item.name.ljust(15)} "
        f"{str(item.quantity).rjust(5)} "
        f"Rs.{item.total():>9,.2f}\n"
    )

subtotal = invoice.total()
tax = subtotal * TAX_RATE
grand_total = subtotal + tax

template += f"""
-----------------------------
Subtotal : Rs.{subtotal:,.2f}
Tax (18%): Rs.{tax:,.2f}
Total    : Rs.{grand_total:,.2f}
=============================
"""

print("\nSample Invoice")
print(template)


# 3. __str__ and __repr__

print("String:", invoice)
print("Representation:", repr(invoice))
print("Line:", items[0])
print("Line Representation:", repr(items[0]))


# 4. Final demonstration
print("\nTax Rate:", TAX_RATE)

# TAX_RATE = 0.20
# A static type checker such as mypy reports:
# Cannot assign to final name "TAX_RATE"


# 5. Printable Protocol

class Printable(Protocol):
    def print_data(self):
        ...


class Report:
    def print_data(self):
        print("Printing Report")


class Bill:
    def print_data(self):
        print("Printing Bill")


def display(obj: Printable):
    obj.print_data()


display(Report())
display(Bill())
