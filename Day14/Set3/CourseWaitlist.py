
import heapq
from functools import total_ordering


# Learner class
@total_ordering
class Learner:
    def __init__(self, learner_id, name, course, score, seniority, registration):
        self.learner_id = learner_id
        self.name = name
        self.course = course
        self.score = score
        self.seniority = seniority
        self.registration = registration

    def __eq__(self, other):
        return (
            isinstance(other, Learner)
            and self.learner_id == other.learner_id
        )

    def __lt__(self, other):
        return (
            self.course, -self.score, self.name
        ) < (
            other.course, -other.score, other.name
        )

    def __repr__(self):
        return f"{self.name} - {self.course} - {self.score}"


# Sample registrations
learners = [
    Learner(1, "Asha", "Python", 90, 3, 1),
    Learner(2, "Ravi", "Java", 85, 1, 2),
    Learner(3, "Priya", "Python", 95, 2, 3),
    Learner(4, "John", "Java", 80, 3, 4),
    Learner(1, "Asha", "Python", 90, 3, 5),
    Learner(5, "Kumar", "Python", 88, 1, 6),
]


# 1. Waitlist using heapq
# Higher seniority first, then earlier registration
waitlist = []

for learner in learners:
    heapq.heappush(
        waitlist,
        (-learner.seniority, learner.registration, learner.learner_id, learner)
    )

print("Waitlist Promotion Order:")

while waitlist:
    item = heapq.heappop(waitlist)
    print(item[3].name, item[3].seniority)


# 2. Remove duplicate registrations using set
unique_learners = {}
seen = set()

for learner in learners:
    if learner.learner_id not in seen:
        seen.add(learner.learner_id)
        unique_learners[learner.learner_id] = learner

final_roster = list(unique_learners.values())

print("\nOriginal Registrations:", len(learners))
print("Unique Registrations:", len(final_roster))
print("Duplicates Removed:", len(learners) - len(final_roster))


# 3. Sort roster by course, score and name
sorted_roster = sorted(
    final_roster,
    key=lambda x: (x.course, -x.score, x.name)
)

print("\nFinal Roster:")

for learner in sorted_roster:
    print(learner)

# Comparator-style comparison using total_ordering
print("\nComparison:", final_roster[0] < final_roster[1])


# 4. Generator-based iterator
def learner_batches(learners, batch_size):
    for i in range(0, len(learners), batch_size):
        yield learners[i:i + batch_size]


print("\nLearner Batches:")

for batch in learner_batches(sorted_roster, 2):
    print("Batch:")
    for learner in batch:
        print(learner.name)


# 5. Frozenset for mandatory prerequisites
mandatory_courses = frozenset({"Python Basics", "Programming Fundamentals"})

completed_courses = {
    "Python Basics",
    "Programming Fundamentals",
    "SQL"
}

print("\nMandatory Courses:", mandatory_courses)

if mandatory_courses.issubset(completed_courses):
    print("Learner is eligible")
else:
    print("Learner is not eligible")
