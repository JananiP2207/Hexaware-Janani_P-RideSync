
import heapq
from functools import total_ordering


# --------------------------------------------------
# TASK 1: Course waitlist using heapq
# Senior learners and earlier registrations first
# --------------------------------------------------

class Learner:

    def __init__(
        self, learner_id, name, course,
        senior, registration_time, score,
        prerequisites
    ):
        self.learner_id = learner_id
        self.name = name
        self.course = course
        self.senior = senior
        self.registration_time = registration_time
        self.score = score
        self.prerequisites = set(prerequisites)

    def __repr__(self):
        return f"{self.learner_id} - {self.name}"


learners = [
    Learner("L101", "Asha", "Python", True, 1, 90, ["Python Basics", "Programming"]),
    Learner("L102", "Bala", "Python", False, 2, 85, ["Python Basics"]),
    Learner("L103", "Charan", "Java", True, 3, 88, ["Java Basics", "Programming"]),
    Learner("L104", "Divya", "Python", True, 4, 95, ["Python Basics", "Programming"]),
    Learner("L105", "Esha", "Java", False, 5, 78, ["Java Basics"]),
    Learner("L106", "Farhan", "Python", False, 6, 82, ["Python Basics"]),
    Learner("L107", "Gita", "Java", True, 7, 91, ["Java Basics", "Programming"]),
    Learner("L108", "Hari", "Python", False, 8, 75, ["Python Basics"]),
    Learner("L109", "Isha", "Java", False, 9, 87, ["Java Basics"]),
    Learner("L110", "Jaya", "Python", True, 10, 89, ["Python Basics", "Programming"])
]

print("TASK 1: COURSE WAITLIST")

waitlist = []

for learner in learners:
    heapq.heappush(
        waitlist,
        (
            -int(learner.senior),
            learner.registration_time,
            learner.learner_id,
            learner
        )
    )

print("Promotion order:")

while waitlist:
    priority, registration_time, learner_id, learner = heapq.heappop(waitlist)

    print(
        learner.learner_id,
        learner.name,
        "Senior:", learner.senior,
        "Registration:", learner.registration_time
    )


# --------------------------------------------------
# TASK 2: Remove duplicate registrations using set
# --------------------------------------------------

print("\nTASK 2: DUPLICATE REGISTRATION REMOVAL")

registrations = [
    ("L101", "Python"),
    ("L102", "Python"),
    ("L103", "Java"),
    ("L104", "Python"),
    ("L101", "Python"),
    ("L105", "Java"),
    ("L106", "Python"),
    ("L102", "Python"),
    ("L107", "Java"),
    ("L108", "Python"),
    ("L109", "Java"),
    ("L110", "Python"),
    ("L103", "Java")
]

unique_registrations = []
seen_registrations = set()

for registration in registrations:
    if registration not in seen_registrations:
        seen_registrations.add(registration)
        unique_registrations.append(registration)

removed_count = len(registrations) - len(unique_registrations)

print("Original registrations:", len(registrations))
print("Unique registrations:", len(unique_registrations))
print("Duplicates removed:", removed_count)

print("Unique registration list:")
for registration in unique_registrations:
    print(registration)


# --------------------------------------------------
# TASK 3: Sort final roster
# By course, score descending and name
# Compare with total_ordering
# --------------------------------------------------

print("\nTASK 3: FINAL ROSTER SORTING")

@total_ordering
class RosterEntry:

    def __init__(self, learner):
        self.learner = learner

    def __eq__(self, other):
        if not isinstance(other, RosterEntry):
            return NotImplemented

        return self.learner.learner_id == other.learner.learner_id

    def __lt__(self, other):
        if not isinstance(other, RosterEntry):
            return NotImplemented

        first = self.learner
        second = other.learner

        return (
            first.course,
            -first.score,
            first.name.lower()
        ) < (
            second.course,
            -second.score,
            second.name.lower()
        )

    def __str__(self):
        learner = self.learner
        return (
            f"{learner.learner_id} | {learner.name} | "
            f"{learner.course} | Score: {learner.score}"
        )


# Use only unique registrations
unique_learners = []

for learner in learners:
    if (learner.learner_id, learner.course) in seen_registrations:
        unique_learners.append(learner)

# Sort using key function
sorted_roster = sorted(
    unique_learners,
    key=lambda learner: (
        learner.course,
        -learner.score,
        learner.name.lower()
    )
)

print("Sorted roster using key function:")

for learner in sorted_roster:
    print(
        learner.learner_id,
        learner.name,
        learner.course,
        learner.score
    )

print("\nSorting using total_ordering:")

roster_entries = [RosterEntry(learner) for learner in unique_learners]

for entry in sorted(roster_entries):
    print(entry)


# --------------------------------------------------
# TASK 4: Generator-based iterator
# Yield learners one batch at a time
# --------------------------------------------------

print("\nTASK 4: GENERATOR-BASED BATCH ITERATOR")


def learner_batches(roster, batch_size):
    for start in range(0, len(roster), batch_size):
        yield roster[start:start + batch_size]


batch_generator = learner_batches(sorted_roster, 3)

batch_number = 1

for batch in batch_generator:
    print(f"\nBatch {batch_number}:")

    for learner in batch:
        print(learner.learner_id, learner.name, learner.course)

    batch_number += 1


# --------------------------------------------------
# TASK 5: frozenset and prerequisite eligibility
# --------------------------------------------------

print("\nTASK 5: PREREQUISITE ELIGIBILITY")

mandatory_prerequisites = frozenset({
    "Python Basics",
    "Programming"
})

print("Mandatory prerequisites:", mandatory_prerequisites)

eligibility_learners = [
    Learner("L201", "Kiran", "Python", False, 11, 80,
            ["Python Basics", "Programming", "SQL"]),

    Learner("L202", "Latha", "Python", False, 12, 85,
            ["Python Basics"]),

    Learner("L203", "Manoj", "Python", False, 13, 90,
            ["Python Basics", "Programming"]),

    Learner("L204", "Nila", "Python", False, 14, 75,
            ["SQL", "Programming"])
]

for learner in eligibility_learners:

    completed = set(learner.prerequisites)

    # Check whether all mandatory prerequisites are completed
    missing = mandatory_prerequisites - completed

    if mandatory_prerequisites.issubset(completed):
        print(learner.name, "- Eligible")
    else:
        print(learner.name, "- Not Eligible")
        print("Missing prerequisites:", missing)
