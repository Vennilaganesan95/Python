from abc import ABC, abstractmethod
from datetime import datetime

# ===== Abstract Base Class =====
class Person(ABC):
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    @abstractmethod
    def role(self):
        pass  # Must be implemented by subclasses

# ===== Doctor Class =====
class Doctor(Person):
    def __init__(self, name, age, gender, specialty):
        super().__init__(name, age, gender)
        self.specialty = specialty
        self.patients = []  # Aggregation: list of patients

    def role(self):
        return f"Doctor ({self.specialty})"

    def assign_patient(self, patient):
        self.patients.append(patient)
        print(f"Patient {patient.name} assigned to Dr. {self.name}")

    def generate_prescription(self, patient, medication):
        prescription = Prescription(self, patient, medication)
        print(f"Prescription generated for {patient.name} by Dr. {self.name}")
        return prescription

# ===== Patient Class =====
class Patient(Person):
    def __init__(self, name, age, gender, patient_id):
        super().__init__(name, age, gender)
        self.patient_id = patient_id
        self.appointments = []

    def role(self):
        return "Patient"

    def book_appointment(self, doctor, date_time):
        appointment = Appointment(self, doctor, date_time)
        self.appointments.append(appointment)
        doctor.assign_patient(self)
        print(f"Appointment booked with Dr. {doctor.name} on {date_time}")
        return appointment

# ===== Appointment Class =====
class Appointment:
    def __init__(self, patient, doctor, date_time):
        self.patient = patient
        self.doctor = doctor
        self.date_time = date_time

    def __repr__(self):
        return f"Appointment({self.patient.name}, {self.doctor.name}, {self.date_time})"

# ===== Prescription Class =====
class Prescription:
    def __init__(self, doctor, patient, medication):
        self.doctor = doctor
        self.patient = patient
        self.medication = medication
        self.date_issued = datetime.now()

    def __repr__(self):
        return (f"Prescription for {self.patient.name} by Dr. {self.doctor.name}\n"
                f"Medication: {self.medication}\nDate: {self.date_issued.strftime('%Y-%m-%d %H:%M')}")

# ===== Example Usage =====

# Create Doctors
doc1 = Doctor("Smith", 45, "Male", "Cardiologist")
doc2 = Doctor("Alice", 38, "Female", "Dermatologist")

# Create Patients
pat1 = Patient("Vennila", 30, "Female", "P001")
pat2 = Patient("Arun", 28, "Male", "P002")

# Book Appointments
appt1 = pat1.book_appointment(doc1, "2025-09-01 10:00")
appt2 = pat2.book_appointment(doc2, "2025-09-02 11:00")

# Generate Prescriptions
presc1 = doc1.generate_prescription(pat1, "Aspirin 75mg")
presc2 = doc2.generate_prescription(pat2, "Hydrocortisone Cream")

# Print summaries
print(appt1)
print(appt2)
print(presc1)
print(presc2)
