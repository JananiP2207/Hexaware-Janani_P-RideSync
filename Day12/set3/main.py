
from enum import Enum
from abc import ABC, abstractmethod


# ==================================================
# TASK 1: VISIT TYPE ENUM AND ABSTRACT VISIT CLASS
# ==================================================

class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"


class Visit(ABC):

    def __init__(self, patient, doctor, patient_id, visit_type):
        self.patient = patient
        self.doctor = doctor
        self.__patient_id = patient_id
        self.visit_type = visit_type

    # Read-only property
    @property
    def patient_id(self):
        return self.__patient_id

    @abstractmethod
    def calculate_bill(self):
        pass


# ==================================================
# TASK 2: IMPLEMENT THREE VISIT SUBCLASSES
# ==================================================

class OutPatientVisit(Visit):

    def __init__(self, patient, doctor, patient_id):
        super().__init__(
            patient, doctor, patient_id, VisitType.OUTPATIENT
        )

    def calculate_bill(self):
        consultation_fee = 500
        medicine_charge = 300
        return consultation_fee + medicine_charge


class InPatientVisit(Visit):

    def __init__(self, patient, doctor, patient_id, days):
        super().__init__(
            patient, doctor, patient_id, VisitType.INPATIENT
        )
        self.days = days

    def calculate_bill(self):
        per_day_charge = 2000
        medicine_charge = 1000
        return (per_day_charge * self.days) + medicine_charge


class EmergencyVisit(Visit):

    def __init__(self, patient, doctor, patient_id):
        super().__init__(
            patient, doctor, patient_id, VisitType.EMERGENCY
        )

    def calculate_bill(self):
        consultation_fee = 1000
        treatment_charge = 2000
        emergency_surcharge = 1500

        return consultation_fee + treatment_charge + emergency_surcharge


# ==================================================
# TASK 3: PATIENT AND DOCTOR CLASSES
# ==================================================

class Patient:

    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name


class Doctor:

    def __init__(self, doctor_id, name, department):
        self.doctor_id = doctor_id
        self.name = name
        self.department = department


# ==================================================
# TASK 4: STORE VISITS AND GENERATE BILL SUMMARY
# ==================================================

patient1 = Patient("P101", "Arun")
patient2 = Patient("P102", "Bala")
patient3 = Patient("P103", "Charan")
patient4 = Patient("P104", "Divya")
patient5 = Patient("P105", "Esha")
patient6 = Patient("P106", "Farhan")

doctor1 = Doctor("D101", "Dr. Kumar", "General")
doctor2 = Doctor("D102", "Dr. Priya", "Cardiology")
doctor3 = Doctor("D103", "Dr. Ravi", "Emergency")

visits = [
    OutPatientVisit(patient1, doctor1, "P101"),
    InPatientVisit(patient2, doctor2, "P102", 3),
    EmergencyVisit(patient3, doctor3, "P103"),
    OutPatientVisit(patient4, doctor1, "P104"),
    InPatientVisit(patient5, doctor2, "P105", 2),
    EmergencyVisit(patient6, doctor3, "P106")
]

print("\n========== HOSPITAL BILL SUMMARY ==========")

total_revenue = 0

# Single polymorphic loop
for visit in visits:

    bill = visit.calculate_bill()
    total_revenue += bill

    print(
        f"Patient ID: {visit.patient_id} | "
        f"Patient: {visit.patient.name} | "
        f"Doctor: {visit.doctor.name} | "
        f"Visit Type: {visit.visit_type.value} | "
        f"Bill: Rs. {bill:.2f}"
    )

print("-------------------------------------------")
print(f"Total Hospital Revenue: Rs. {total_revenue:.2f}")


# Nested list: department-wise monthly totals
department_totals = [
    [5000, 6000, 7000],   # General
    [8000, 9000, 7500],   # Cardiology
    [10000, 12000, 11000] # Emergency
]

departments = ["General", "Cardiology", "Emergency"]
months = ["January", "February", "March"]

print("\n========== DEPARTMENT-WISE MONTHLY TOTALS ==========")

# Calculate department-wise row totals
for i in range(len(department_totals)):
    row_total = sum(department_totals[i])
    print(f"{departments[i]} Total: Rs. {row_total:.2f}")

# Calculate month-wise column totals
print("\nMONTH-WISE TOTALS")

for j in range(len(months)):
    column_total = 0

    for i in range(len(department_totals)):
        column_total += department_totals[i][j]

    print(f"{months[j]}: Rs. {column_total:.2f}")

overall_total = sum(sum(row) for row in department_totals)

print(f"\nOverall Collection: Rs. {overall_total:.2f}")


# ==================================================
# TASK 5: INHERITANCE VS COMPOSITION
# ==================================================

print("\n========== COMPOSITION DEMONSTRATION ==========")

print("Patient:", visits[0].patient.name)
print("Doctor:", visits[0].doctor.name)
print("Visit:", visits[0].visit_type.value)


# Demonstrate read-only patient identifier
print("\n========== PROPERTY VALIDATION TEST ==========")

try:
    visits[0].patient_id = "P999"
except AttributeError:
    print("Error: Patient ID is read-only.")
