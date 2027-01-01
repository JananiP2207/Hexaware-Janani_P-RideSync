
from dataclasses import dataclass, FrozenInstanceError
from datetime import date


# --------------------------------------------------
# TASK 1: Learner and Course classes
# Using __eq__ and __hash__
# --------------------------------------------------

class Learner:
    def __init__(self, learner_id, name):
        self.__learner_id = learner_id
        self.name = name

    @property
    def learner_id(self):
        return self.__learner_id

    def __eq__(self, other):
        if not isinstance(other, Learner):
            return False
        return self.learner_id == other.learner_id

    def __hash__(self):
        return hash(self.learner_id)

    def __repr__(self):
        return f"Learner({self.learner_id}, {self.name})"

    # TASK 5: Static method
    @staticmethod
    def is_valid_learner_id(learner_id):
        return (
            isinstance(learner_id, str)
            and len(learner_id) == 4
            and learner_id.startswith("L")
            and learner_id[1:].isdigit()
        )

    # TASK 5: Class method
    @classmethod
    def from_dict(cls, data):
        if not cls.is_valid_learner_id(data["learner_id"]):
            raise ValueError("Invalid learner ID")

        return cls(data["learner_id"], data["name"])


class Course:
    def __init__(self, course_code, title):
        self.course_code = course_code
        self.title = title

    def __eq__(self, other):
        if not isinstance(other, Course):
            return False
        return self.course_code == other.course_code

    def __hash__(self):
        return hash(self.course_code)

    def __repr__(self):
        return f"Course({self.course_code}, {self.title})"


print("TASK 1: Dictionary Keys")

learner1 = Learner("L101", "Asha")
learner2 = Learner("L102", "Bala")
learner_duplicate = Learner("L101", "Asha New")

attendance_by_learner = {
    learner1: 90,
    learner2: 85
}

print("Attendance:", attendance_by_learner)
print("Lookup using duplicate learner:", attendance_by_learner[learner_duplicate])

course1 = Course("PY101", "Python")
course2 = Course("DB101", "Database")
course_duplicate = Course("PY101", "Python Programming")

course_attendance = {
    course1: 90,
    course2: 75
}

print("Course lookup:", course_attendance[course_duplicate])


# --------------------------------------------------
# TASK 2: Generate formatted attendance report
# --------------------------------------------------

print("\nTASK 2: Attendance Report")

attendance_data = [
    ("L101", "Asha", 18, 20),
    ("L102", "Bala", 17, 20),
    ("L103", "Charan", 15, 20),
    ("L104", "Divya", 19, 20)
]

print("TRAINING DEPARTMENT".center(65, "="))
print("BATCH ATTENDANCE REPORT".center(65))
print("-" * 65)

header = (
    "Learner ID".ljust(15)
    + "Name".ljust(15)
    + "Attended".rjust(12)
    + "Total".rjust(10)
    + "Percentage".rjust(13)
)

print(header)
print("-" * 65)

for learner_id, name, attended, total in attendance_data:
    percentage = (attended / total) * 100

    row = (
        learner_id.ljust(15)
        + name.ljust(15)
        + str(attended).rjust(12)
        + str(total).rjust(10)
        + format(percentage, ".1f").rjust(10)
        + "%"
    )

    print(row)

print("=" * 65)


# --------------------------------------------------
# TASK 3: Parse and validate attendance lines
# --------------------------------------------------

print("\nTASK 3: Parsing Attendance Records")

raw_lines = [
    "L101|Asha|2024-03-01|P",
    "L102|Bala|2024-03-01|A",
    "L103|Charan|2024-03-01|P",
    "INVALID LINE",
    "L104|Divya|2024-03-01|X",
    "L105||2024-03-01|P",
    "L106|Esha|2024-13-01|P"
]

valid_records = []
malformed_lines = []

for line in raw_lines:
    parts = line.strip().split("|")

    if len(parts) != 4:
        malformed_lines.append(line)
        continue

    learner_id, name, attendance_date, status = parts

    if not learner_id or not name or not attendance_date:
        malformed_lines.append(line)
        continue

    if not Learner.is_valid_learner_id(learner_id):
        malformed_lines.append(line)
        continue

    if status not in ("P", "A"):
        malformed_lines.append(line)
        continue

    try:
        date.fromisoformat(attendance_date)
    except ValueError:
        malformed_lines.append(line)
        continue

    valid_records.append((learner_id, name, attendance_date, status))

print("Valid Records:")
for record in valid_records:
    print(record)

print("\nMalformed Records:")
for line in malformed_lines:
    print("Invalid:", line)


# --------------------------------------------------
# TASK 4: Immutable AttendanceRecord
# Using frozen dataclass
# --------------------------------------------------

print("\nTASK 4: Immutable Attendance Record")

@dataclass(frozen=True)
class AttendanceRecord:
    learner_id: str
    learner_name: str
    attendance_date: str
    status: str


record = AttendanceRecord(
    "L101",
    "Asha",
    "2024-03-01",
    "P"
)

print("Attendance Record:", record)

try:
    record.status = "A"
except FrozenInstanceError:
    print("Modification failed: Record is immutable")


# --------------------------------------------------
# TASK 5: Static method and Class method
# --------------------------------------------------

print("\nTASK 5: Static Method and Class Method")

print("Valid ID L101:",
      Learner.is_valid_learner_id("L101"))

print("Invalid ID ABC1:",
      Learner.is_valid_learner_id("ABC1"))

learner_data = {
    "learner_id": "L105",
    "name": "Esha"
}

new_learner = Learner.from_dict(learner_data)

print("Learner created from dictionary:", new_learner)
