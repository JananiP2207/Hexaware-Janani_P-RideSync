
from dataclasses import dataclass
from collections import Counter, defaultdict
from operator import attrgetter
import heapq


# --------------------------------------------------
# TASK 1: Ticket class and duplicate removal
# --------------------------------------------------

@dataclass
class Ticket:
    ticket_no: str
    user: str
    summary: str
    priority: int
    created_at: str
    category: str
    resolved: bool


tickets = [
    Ticket("T001", "Asha", "Login issue", 5, "2024-03-01 09:00", "Technical", False),
    Ticket("T002", "Bala", "Payment failed", 4, "2024-03-01 09:15", "Payment", False),
    Ticket("T003", "Charan", "Password reset", 3, "2024-03-01 09:30", "Account", True),
    Ticket("T004", "Divya", "Page not loading", 5, "2024-03-01 09:45", "Technical", False),
    Ticket("T005", "Esha", "Refund request", 2, "2024-03-01 10:00", "Payment", False),
    Ticket("T006", "Asha", "Login issue", 3, "2024-03-01 10:30", "Technical", False),
    Ticket("T007", "Farhan", "App crash", 5, "2024-03-01 10:45", "Technical", False),
    Ticket("T008", "Gita", "Update profile", 1, "2024-03-01 11:00", "Account", True),
    Ticket("T009", "Hari", "Payment failed", 4, "2024-03-01 11:15", "Payment", False),
    Ticket("T010", "Isha", "Slow response", 3, "2024-03-01 11:30", "Performance", False),
    Ticket("T011", "Bala", "Payment failed", 5, "2024-03-01 11:45", "Payment", False),
    Ticket("T012", "Jaya", "Email not received", 2, "2024-03-01 12:00", "Account", True),
    Ticket("T013", "Kiran", "App crash", 5, "2024-03-01 12:15", "Technical", False),
    Ticket("T014", "Latha", "Incorrect bill", 4, "2024-03-01 12:30", "Payment", False),
    Ticket("T015", "Manoj", "Slow response", 3, "2024-03-01 12:45", "Performance", False),
    Ticket("T016", "Nila", "Login issue", 4, "2024-03-01 13:00", "Technical", True),
    Ticket("T017", "Omar", "Password reset", 2, "2024-03-01 13:15", "Account", False),
    Ticket("T018", "Priya", "Refund request", 4, "2024-03-01 13:30", "Payment", False),
    Ticket("T019", "Ravi", "Page not loading", 5, "2024-03-01 13:45", "Technical", False),
    Ticket("T020", "Sara", "Email not received", 3, "2024-03-01 14:00", "Account", False),
    Ticket("T021", "Asha", "Login issue", 4, "2024-03-01 14:15", "Technical", False),
    Ticket("T022", "Bala", "Payment failed", 3, "2024-03-01 14:30", "Payment", False),
    Ticket("T023", "Tara", "Slow response", 2, "2024-03-01 14:45", "Performance", True),
    Ticket("T024", "Uma", "App crash", 5, "2024-03-01 15:00", "Technical", False),
    Ticket("T025", "Vijay", "Incorrect bill", 4, "2024-03-01 15:15", "Payment", False),
    Ticket("T026", "Wafa", "Update profile", 1, "2024-03-01 15:30", "Account", True),
    Ticket("T027", "Xavier", "Password reset", 3, "2024-03-01 15:45", "Account", False),
    Ticket("T028", "Yamini", "Refund request", 4, "2024-03-01 16:00", "Payment", False),
    Ticket("T029", "Zara", "Page not loading", 5, "2024-03-01 16:15", "Technical", False),
    Ticket("T030", "Arun", "Network error", 3, "2024-03-01 16:30", "Technical", False)
]

print("TASK 1: DUPLICATE TICKET REMOVAL")

# Sort by creation time so the earliest ticket is kept
tickets_by_time = sorted(tickets, key=attrgetter("created_at"))

seen = set()
unique_tickets = []

for ticket in tickets_by_time:
    duplicate_key = (ticket.user, ticket.summary.lower())

    if duplicate_key not in seen:
        seen.add(duplicate_key)
        unique_tickets.append(ticket)

removed_count = len(tickets) - len(unique_tickets)

print("Original tickets:", len(tickets))
print("Unique tickets:", len(unique_tickets))
print("Duplicates removed:", removed_count)

print("\nTickets after duplicate removal:")
for ticket in unique_tickets:
    print(ticket.ticket_no, ticket.user, ticket.summary)


# --------------------------------------------------
# TASK 2: Sort tickets by priority, time and number
# Using key function and attrgetter
# --------------------------------------------------

print("\nTASK 2: SORTED TICKET LIST")

# First sort by ticket number and creation time
sorted_tickets = sorted(
    unique_tickets,
    key=attrgetter("ticket_no")
)

sorted_tickets = sorted(
    sorted_tickets,
    key=attrgetter("created_at")
)

# Stable sort by priority in descending order
sorted_tickets = sorted(
    sorted_tickets,
    key=lambda ticket: ticket.priority,
    reverse=True
)

for ticket in sorted_tickets:
    print(
        ticket.ticket_no,
        ticket.priority,
        ticket.created_at,
        ticket.user
    )


# --------------------------------------------------
# TASK 3: Priority work queue using heapq
# --------------------------------------------------

print("\nTASK 3: PRIORITY WORK QUEUE")

work_queue = []

for ticket in unique_tickets:
    heapq.heappush(
        work_queue,
        (
            -ticket.priority,
            ticket.created_at,
            ticket.ticket_no,
            ticket
        )
    )

print("Tickets served in priority order:")

while work_queue:
    priority, created_at, ticket_no, ticket = heapq.heappop(work_queue)

    print(
        ticket.ticket_no,
        "Priority:", ticket.priority,
        "User:", ticket.user
    )


# --------------------------------------------------
# TASK 4: Counter and defaultdict reports
# --------------------------------------------------

print("\nTASK 4: TICKET REPORTS")

# Counter: count tickets by category
category_count = Counter(
    ticket.category for ticket in unique_tickets
)

print("Tickets per category:")
for category, count in category_count.items():
    print(category, ":", count)

# defaultdict: group tickets by user
user_tickets = defaultdict(list)

for ticket in unique_tickets:
    user_tickets[ticket.user].append(ticket.ticket_no)

print("\nTickets per user:")
for user, ticket_numbers in sorted(user_tickets.items()):
    print(user, ":", ticket_numbers)


# --------------------------------------------------
# TASK 5: Custom iterator for unresolved tickets
# --------------------------------------------------

print("\nTASK 5: UNRESOLVED TICKETS ITERATOR")


class UnresolvedTicketIterator:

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


unresolved_iterator = UnresolvedTicketIterator(unique_tickets)

print("Unresolved tickets:")

for ticket in unresolved_iterator:
    print(ticket.ticket_no, ticket.user, ticket.summary)

print("\nTotal unresolved tickets:",
      sum(1 for ticket in unique_tickets if not ticket.resolved))
