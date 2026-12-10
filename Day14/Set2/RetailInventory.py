
from collections import deque
from functools import total_ordering
from typing import TypeVar, Generic


# 2. Product class with total_ordering
@total_ordering
class Product:
    def __init__(self, sku, name, category, stock):
        self.sku = sku
        self.name = name
        self.category = category
        self.stock = stock

    def __eq__(self, other):
        return isinstance(other, Product) and self.sku == other.sku

    def __lt__(self, other):
        return self.sku < other.sku

    def __repr__(self):
        return f"{self.sku}: {self.name} ({self.stock})"


# 1. Inventory dictionary
inventory = {}


def add_product(product):
    inventory[product.sku] = product


def update_stock(sku, quantity):
    if sku in inventory:
        inventory[sku].stock = quantity


def remove_product(sku):
    inventory.pop(sku, None)


def low_stock():
    return [
        p for p in inventory.values()
        if p.stock < 10
    ]


add_product(Product("P101", "Laptop", "Electronics", 5))
add_product(Product("P102", "Mouse", "Electronics", 25))
add_product(Product("P103", "Chair", "Furniture", 15))
add_product(Product("P104", "Table", "Furniture", 4))
add_product(Product("P105", "Keyboard", "Electronics", 30))

print("Inventory:")
for product in inventory.values():
    print(product)

update_stock("P101", 20)
remove_product("P104")

print("\nLow Stock Products:")
for product in low_stock():
    print(product)


# 2. Sort by category, stock descending and name
sorted_products = sorted(
    inventory.values(),
    key=lambda p: (p.category, -p.stock, p.name)
)

print("\nSorted Products:")
for product in sorted_products:
    print(product)

# Demonstrate total_ordering
p1 = Product("P101", "Laptop", "Electronics", 20)
p2 = Product("P102", "Mouse", "Electronics", 25)

print("\nProduct Comparison:", p1 < p2)
print("Product Equality:", p1 == p2)


# 3. Deque for last 10 stock movements
activity = deque(maxlen=10)

for i in range(1, 13):
    activity.append(f"Stock movement {i}")

print("\nRecent Activities:")
for movement in activity:
    print(movement)


# 4. Generic Repository
T = TypeVar("T")


class Repository(Generic[T]):
    def __init__(self):
        self.items = []

    def add(self, item: T):
        self.items.append(item)

    def get_all(self):
        return self.items


class Supplier:
    def __init__(self, supplier_id, name):
        self.supplier_id = supplier_id
        self.name = name

    def __repr__(self):
        return f"{self.supplier_id}: {self.name}"


product_repo = Repository[Product]()
supplier_repo = Repository[Supplier]()

product_repo.add(Product("P106", "Monitor", "Electronics", 12))
supplier_repo.add(Supplier(1, "ABC Suppliers"))

print("\nRepository Products:", product_repo.get_all())
print("Repository Suppliers:", supplier_repo.get_all())


# 5. Integer caching and is vs ==
a = 100
b = 100

x = 1000
y = 1000

print("\nSmall Integer:")
print(a == b)
print(a is b)

print("\nLarge Integer:")
print(x == y)
print(x is y)
