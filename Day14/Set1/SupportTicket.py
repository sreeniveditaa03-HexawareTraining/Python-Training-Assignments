
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta
from operator import attrgetter
import heapq


# Ticket class
@dataclass
class Ticket:
    number: int
    user: str
    summary: str
    priority: int
    created: datetime
    category: str
    resolved: bool = False


# 30 sample tickets
tickets = []

users = ["Asha", "Ravi", "Priya", "John", "Kumar"]
categories = ["Network", "Software", "Hardware"]

for i in range(30):
    tickets.append(
        Ticket(
            i + 1,
            users[i % 5],
            f"Issue {i % 10}",
            (i % 5) + 1,
            datetime(2026, 12, 1) + timedelta(hours=i),
            categories[i % 3],
            i % 4 == 0
        )
    )


# 1. Remove duplicates and keep earliest ticket
unique = {}

for ticket in tickets:
    key = (ticket.user, ticket.summary)

    if key not in unique or ticket.created < unique[key].created:
        unique[key] = ticket

deduplicated = list(unique.values())

print("Original Tickets:", len(tickets))
print("Unique Tickets:", len(deduplicated))
print("Duplicates Removed:", len(tickets) - len(deduplicated))


# 2. Sort by priority, date and ticket number
sorted_tickets = sorted(
    deduplicated,
    key=lambda t: (-t.priority, t.created, t.number)
)

print("\nSorted Tickets:")

for ticket in sorted_tickets:
    print(ticket.number, ticket.priority, ticket.user)

# Using operator.attrgetter
by_number = sorted(deduplicated, key=attrgetter("number"))


# 3. Priority queue using heapq
queue = []

for ticket in deduplicated:
    heapq.heappush(
        queue,
        (-ticket.priority, ticket.created, ticket.number, ticket)
    )

print("\nPriority Queue:")

while queue:
    item = heapq.heappop(queue)
    print("Serving:", item[3].number, "Priority:", item[3].priority)


# 4. Counter and defaultdict
category_count = Counter(t.category for t in tickets)

user_tickets = defaultdict(list)

for ticket in tickets:
    user_tickets[ticket.user].append(ticket.number)

print("\nTickets Per Category:")
print(category_count)

print("\nTickets Per User:")
for user, numbers in user_tickets.items():
    print(user, len(numbers))


# 5. Custom iterator for unresolved tickets
class UnresolvedIterator:
    def __init__(self, tickets):
        self.tickets = tickets
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.tickets):
            ticket = self.tickets[self.index]
            self.index += 1

            if not ticket.resolved:
                return ticket

        raise StopIteration


print("\nUnresolved Tickets:")

for ticket in UnresolvedIterator(tickets):
    print(ticket.number, ticket.user, ticket.summary)
