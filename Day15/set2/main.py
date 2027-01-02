
from functools import reduce


# ==================================================
# TASK 1: CALLABLE CLASS – DiscountRule
# ==================================================

class DiscountRule:
    def __init__(self, name, discount_rate):
        self.name = name
        self.discount_rate = discount_rate

    def __call__(self, amount):
        discount = amount * self.discount_rate
        final_amount = amount - discount

        print(
            f"{self.name}: {self.discount_rate * 100:.0f}% discount "
            f"= {discount:.2f}, Remaining = {final_amount:.2f}"
        )

        return final_amount


# Configure three discount rules
early_bird = DiscountRule("Early Bird", 0.10)
sibling = DiscountRule("Sibling", 0.05)
scholarship = DiscountRule("Scholarship", 0.20)


# ==================================================
# TASK 2: CHAIN DISCOUNTS USING reduce()
# ==================================================

print("\nTASK 1 & 2: DISCOUNT CALCULATION")

school_fee = 50000

discount_rules = [
    early_bird,
    sibling,
    scholarship
]

final_fee = reduce(
    lambda amount, rule: rule(amount),
    discount_rules,
    school_fee
)

print("Original Fee:", school_fee)
print("Final Fee:", round(final_fee, 2))


# ==================================================
# TASK 3: PROCEDURAL FUNCTION VS REFACTORED CODE
# ==================================================

students = [
    {"name": "Asha", "marks": 85, "status": "pass"},
    {"name": "Bala", "marks": 45, "status": "fail"},
    {"name": "Charan", "marks": 92, "status": "pass"},
    {"name": "Divya", "marks": 35, "status": "fail"},
    {"name": "Esha", "marks": 76, "status": "pass"}
]


# Original procedural function
def get_passed_students_original(student_list):
    result = []

    for student in student_list:
        if student["marks"] >= 50:
            result.append(student["name"])

    return result


# Refactored using filter() and map()
def get_passed_students_refactored(student_list):
    passed = filter(
        lambda student: student["marks"] >= 50,
        student_list
    )

    return list(map(lambda student: student["name"], passed))


# Refactored using a comprehension
def get_passed_students_comprehension(student_list):
    return [
        student["name"]
        for student in student_list
        if student["marks"] >= 50
    ]


print("\nTASK 3: ORIGINAL VS REFACTORED")

original_result = get_passed_students_original(students)
refactored_result = get_passed_students_refactored(students)
comprehension_result = get_passed_students_comprehension(students)

print("Original:", original_result)
print("Using filter and map:", refactored_result)
print("Using comprehension:", comprehension_result)


# ==================================================
# TASK 4: BOUND METHODS AND CONSTRUCTOR REFERENCES
# ==================================================

print("\nTASK 4: CALLABLE REFERENCES")


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_name(self):
        return self.name

    def __repr__(self):
        return f"{self.name} ({self.marks})"


student_records = [
    Student("Kiran", 75),
    Student("Asha", 90),
    Student("Bala", 60),
    Student("Divya", 85)
]


# Bound method passed to sorted()
sorted_students = sorted(
    student_records,
    key=lambda student: student.get_name()
)

print("Sorted students:", sorted_students)


# Bound method passed to map()
names = list(map(Student.get_name, student_records))

print("Student names:", names)


# Constructor reference passed to map()
marks = [80, 90, 75, 60]

student_names = ["Manoj", "Nila", "Priya", "Ravi"]

new_students = list(map(Student, student_names, marks))

print("New student objects:", new_students)


# Dictionary dispatch table
operations = {
    "total": sum,
    "maximum": max,
    "minimum": min
}

print("Total marks:", operations["total"](marks))
print("Highest marks:", operations["maximum"](marks))
print("Lowest marks:", operations["minimum"](marks))


# ==================================================
# TASK 5: CLOSURE LATE-BINDING PROBLEM
# ==================================================

print("\nTASK 5: CLOSURE LATE-BINDING")

# Incorrect approach
wrong_functions = []

for i in range(3):
    wrong_functions.append(lambda: i)

print("Late binding result:", [func() for func in wrong_functions])


# Correct approach using default arguments
correct_functions = []

for i in range(3):
    correct_functions.append(lambda i=i: i)

print("Fixed result:", [func() for func in correct_functions])


# ==================================================
# UNIT-TEST STYLE ASSERTIONS
# ==================================================

print("\nUNIT TESTS")

# Discount tests
assert round(early_bird(1000), 2) == 900.00
assert round(sibling(1000), 2) == 950.00
assert round(scholarship(1000), 2) == 800.00

# Refactoring tests
assert original_result == refactored_result
assert original_result == comprehension_result

# Callable tests
assert names == ["Kiran", "Asha", "Bala", "Divya"]
assert operations["total"](marks) == 305
assert operations["maximum"](marks) == 90

# Closure tests
assert [func() for func in wrong_functions] == [2, 2, 2]
assert [func() for func in correct_functions] == [0, 1, 2]

print("All assertions passed!")
