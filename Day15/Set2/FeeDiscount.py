
from functools import reduce


# 1. Callable DiscountRule class
class DiscountRule:
    def __init__(self, name, percentage):
        self.name = name
        self.percentage = percentage

    def __call__(self, amount):
        discount = amount * self.percentage / 100
        result = amount - discount

        print(
            self.name,
            "Discount:",
            discount,
            "Remaining Fee:",
            result
        )

        return result


early_bird = DiscountRule("Early Bird", 10)
sibling = DiscountRule("Sibling", 5)
scholarship = DiscountRule("Scholarship", 20)


# 2. Chain discounts using reduce
discounts = [early_bird, sibling, scholarship]

initial_fee = 50000

print("Initial Fee:", initial_fee)

final_fee = reduce(
    lambda amount, rule: rule(amount),
    discounts,
    initial_fee
)

print("Final Fee:", final_fee)


# 3. Procedural function
def calculate_fees(marks):
    result = []

    for mark in marks:
        if mark >= 90:
            result.append("A")
        elif mark >= 75:
            result.append("B")
        elif mark >= 50:
            result.append("C")
        else:
            result.append("Fail")

    return result


marks = [95, 80, 60, 30, 88]

print("\nProcedural Result:")
print(calculate_fees(marks))


# Functional refactoring
grade = lambda mark: (
    "A" if mark >= 90 else
    "B" if mark >= 75 else
    "C" if mark >= 50 else
    "Fail"
)

functional_result = [grade(mark) for mark in marks]

print("Functional Result:")
print(functional_result)

assert calculate_fees(marks) == functional_result


# 4. Bound methods and constructor references
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_marks(self):
        return self.marks

    def __repr__(self):
        return f"{self.name}: {self.marks}"


students = [
    Student("Asha", 90),
    Student("Ravi", 75),
    Student("Priya", 95)
]

# Bound method passed to sorted()
sorted_students = sorted(students, key=Student.get_marks)

print("\nSorted Students:")
print(sorted_students)


# map() with bound method
scores = list(map(Student.get_marks, students))
print("Scores:", scores)


# Constructor reference
names = ["John", "Kumar", "Anu"]
new_students = list(map(Student, names, [80, 85, 90]))

print("New Students:", new_students)


# Dictionary dispatch table
operations = {
    "max": max,
    "min": min,
    "sum": sum
}

print("Maximum:", operations["max"](scores))
print("Minimum:", operations["min"](scores))
print("Total:", operations["sum"](scores))


# 5. Closure late-binding problem

# Incorrect approach
functions = []

for i in range(3):
    functions.append(lambda: i)

print("\nLate Binding Problem:")
print([f() for f in functions])


# Correct approach using default argument
functions = []

for i in range(3):
    functions.append(lambda i=i: i)

print("Fixed Late Binding:")
print([f() for f in functions])
