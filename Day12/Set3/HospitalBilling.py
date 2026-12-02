from abc import ABC, abstractmethod
from enum import Enum


class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"


class Patient:
    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name


class Doctor:
    def __init__(self, doctor_id, name, department):
        self.doctor_id = doctor_id
        self.name = name
        self.department = department


class Visit(ABC):
    def __init__(self, patient, doctor, visit_type):
        self.patient = patient
        self.doctor = doctor
        self.visit_type = visit_type

    @property
    def patient_id(self):
        return self.patient.patient_id

    @abstractmethod
    def calculate_bill(self):
        pass


class OutPatientVisit(Visit):
    def calculate_bill(self):
        return 500


class InPatientVisit(Visit):
    def __init__(self, patient, doctor, days):
        super().__init__(patient, doctor, VisitType.INPATIENT)
        self.days = days

    def calculate_bill(self):
        return self.days * 2000


class EmergencyVisit(Visit):
    def calculate_bill(self):
        return 3000 + 1000


# Creating patients
p1 = Patient(101, "Arun")
p2 = Patient(102, "Priya")
p3 = Patient(103, "Kumar")

# Creating doctors
d1 = Doctor(201, "Dr. Ravi", "Cardiology")
d2 = Doctor(202, "Dr. Meena", "Neurology")
d3 = Doctor(203, "Dr. Kumar", "Emergency")

# Creating visits using composition
visits = [
    OutPatientVisit(p1, d1, VisitType.OUTPATIENT),
    InPatientVisit(p2, d2, 3),
    EmergencyVisit(p3, d3, VisitType.EMERGENCY)
]

# Polymorphic billing summary
print("HOSPITAL BILL SUMMARY")

for visit in visits:
    print(
        "Patient ID:", visit.patient_id,
        "| Patient:", visit.patient.name,
        "| Doctor:", visit.doctor.name,
        "| Bill:", visit.calculate_bill()
    )


# Department-wise monthly totals using nested list
monthly_totals = [
    [5000, 6000, 7000],
    [4000, 5000, 6000],
    [3000, 4000, 5000]
]

departments = ["Cardiology", "Neurology", "Emergency"]

print("\nDEPARTMENT-WISE MONTHLY TOTALS")

for i, department in enumerate(departments):
    print(department, "Total:", sum(monthly_totals[i]))

print("\nMONTH-WISE TOTALS")

for col in range(len(monthly_totals[0])):
    total = sum(row[col] for row in monthly_totals)
    print("Month", col + 1, "Total:", total)
