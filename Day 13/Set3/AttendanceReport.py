
from dataclasses import dataclass
from datetime import date


# 1. Learner class
class Learner:
    def __init__(self, learner_id, name):
        self.learner_id = learner_id
        self.name = name

    def __eq__(self, other):
        return isinstance(other, Learner) and self.learner_id == other.learner_id

    def __hash__(self):
        return hash(self.learner_id)

    @staticmethod
    def validate_id(learner_id):
        return learner_id.startswith("L") and learner_id[1:].isdigit()

    @classmethod
    def from_dict(cls, data):
        return cls(data["learner_id"], data["name"])


# Course class
class Course:
    def __init__(self, course_id, course_name):
        self.course_id = course_id
        self.course_name = course_name

    def __eq__(self, other):
        return isinstance(other, Course) and self.course_id == other.course_id

    def __hash__(self):
        return hash(self.course_id)


learner1 = Learner("L101", "Asha")
learner2 = Learner("L102", "Ravi")

course1 = Course("C01", "Python")
course2 = Course("C02", "Java")

attendance = {
    (learner1, course1): 90,
    (learner2, course2): 85
}

print("Dictionary Keys:")
for key, value in attendance.items():
    print(key[0].name, key[1].course_name, value)


# 2. Attendance report formatting

title = "ATTENDANCE REPORT"

print("\n" + title.center(45, "="))
print("Learner".ljust(15), "Course".ljust(15), "Attendance".rjust(10))
print("-" * 45)

for (learner, course), percentage in attendance.items():
    print(
        learner.name.ljust(15),
        course.course_name.ljust(15),
        "{:>9.2f}%".format(percentage)
    )


# 3. Parse and validate attendance lines

records = [
    "L101|Asha|2024-03-01|P",
    "L102|Ravi|2024-03-01|A",
    "L103|Priya|2024-03-02|P",
    "Invalid|Record"
]

print("\nParsed Records:")

for line in records:
    parts = line.strip().split("|")

    if len(parts) != 4:
        print("Malformed line:", line)
        continue

    learner_id, name, date_value, status = parts

    try:
        if not Learner.validate_id(learner_id):
            raise ValueError("Invalid learner ID")

        date.fromisoformat(date_value)

        if status not in ("P", "A"):
            raise ValueError("Invalid attendance status")

        print(learner_id, name, date_value, status)

    except ValueError as e:
        print("Invalid record:", line, "-", e)


# 4. Immutable AttendanceRecord

@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    name: str
    attendance_date: str
    status: str


record = AttendanceRecord("L101", "Asha", "2024-03-01", "P")

print("\nAttendance Record:", record)

try:
    record.status = "A"
except Exception as e:
    print("Modification Error:", type(e).__name__)


# 5. Staticmethod and classmethod

print("\nValid ID:", Learner.validate_id("L101"))
print("Invalid ID:", Learner.validate_id("ABC"))

new_learner = Learner.from_dict({
    "learner_id": "L104",
    "name": "Priya"
})

print("Created Learner:", new_learner.name)
