
from functools import reduce, partial
from datetime import date
from dataclasses import dataclass


# Order class
@dataclass
class Order:
    order_id: int
    amount: float
    pincode: str
    stock: int
    coupon_expiry: date
    payment_mode: str


# 1. Five validation rules
def valid_amount(order):
    return order.amount > 0


def valid_pincode(order):
    return len(order.pincode) == 6 and order.pincode.isdigit()


def stock_available(order):
    return order.stock > 0


def coupon_valid(order):
    return order.coupon_expiry >= date.today()


def payment_allowed(order):
    return order.payment_mode in ["UPI", "Card", "Cash"]


# 2. Combine validation functions
def and_(*functions):
    return lambda x: all(f(x) for f in functions)


def or_(*functions):
    return lambda x: any(f(x) for f in functions)


def negate(function):
    return lambda x: not function(x)


# Create 10 orders
orders = [
    Order(1, 1000, "600001", 10, date(2027, 1, 1), "UPI"),
    Order(2, 2000, "600002", 5, date(2027, 2, 1), "Card"),
    Order(3, -500, "600003", 10, date(2027, 1, 1), "UPI"),
    Order(4, 1500, "123", 5, date(2027, 1, 1), "Cash"),
    Order(5, 3000, "600005", 0, date(2027, 1, 1), "UPI"),
    Order(6, 2500, "600006", 10, date(2020, 1, 1), "Card"),
    Order(7, 4000, "600007", 5, date(2027, 1, 1), "Cash"),
    Order(8, 500, "600008", 2, date(2027, 1, 1), "UPI"),
    Order(9, 700, "600009", 3, date(2027, 1, 1), "Crypto"),
    Order(10, 900, "600010", 8, date(2027, 1, 1), "Card")
]

rules = and_(
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_valid,
    payment_allowed
)

valid_orders = list(filter(rules, orders))

print("Valid Orders:")
for order in valid_orders:
    print(order)


# Demonstrate or_ and negate
print("\nOrders with UPI or Card:")
upi_or_card = or_(
    lambda o: o.payment_mode == "UPI",
    lambda o: o.payment_mode == "Card"
)

print([o.order_id for o in filter(upi_or_card, orders)])

print("Invalid Amount Orders:")
print([o.order_id for o in filter(negate(valid_amount), orders)])


# 3. map and reduce
payable_amounts = list(map(lambda o: o.amount, valid_orders))

total = reduce(lambda a, b: a + b, payable_amounts, 0)

highest = reduce(
    lambda a, b: a if a > b else b,
    payable_amounts,
    0
)

print("\nTotal Payable:", total)
print("Highest Order:", highest)


# 4. partial for state tax calculators
def calculate_tax(amount, rate):
    return amount * rate


tamil_nadu_tax = partial(calculate_tax, rate=0.18)
karnataka_tax = partial(calculate_tax, rate=0.12)
kerala_tax = partial(calculate_tax, rate=0.15)

print("\nTamil Nadu Tax:", tamil_nadu_tax(1000))
print("Karnataka Tax:", karnataka_tax(1000))
print("Kerala Tax:", kerala_tax(1000))


# 5. None handling
def find_order_by_id(order_id):
    for order in orders:
        if order.order_id == order_id:
            return order

    return None


# Before: Unsafe None handling
result = find_order_by_id(50)

if result is None:
    print("\nOrder not found")


# After: Guard clause
def display_order(order_id):
    order = find_order_by_id(order_id)

    if order is None:
        return "Order not found"

    return f"Order found: {order.order_id}"


print(display_order(1))
print(display_order(50))


# Walrus operator
if (order := find_order_by_id(2)) is not None:
    print("Found using walrus:", order)
else:
    print("Order does not exist")
