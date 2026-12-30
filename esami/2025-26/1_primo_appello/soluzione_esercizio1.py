import random
import math


class Patient:
    def __init__(self, age, min_pressure, max_pressure):
        self.age = age
        self.min_pressure = min_pressure
        self.max_pressure = max_pressure

    def average_pressure(self):
        return (self.min_pressure + self.max_pressure) // 2

    def pressure_status(self):
        if self.age < 60:
            if self.max_pressure < 90 or self.min_pressure < 60:
                return "Ipotensione"
            elif self.max_pressure >= 140 or self.min_pressure >= 90:
                return "Ipertensione"
            else:
                return "Normale"
        else:
            if self.max_pressure < 100 or self.min_pressure < 65:
                return "Ipotensione"
            elif self.max_pressure >= 150 or self.min_pressure >= 95:
                return "Ipertensione"
            else:
                return "Normale"

    def is_critical(self):
        return self.max_pressure >= 180 or self.min_pressure >= 110

    def __repr__(self):
        return f"Età: {self.age}, Min: {self.min_pressure}, Max: {self.max_pressure}, Stato: {self.pressure_status()}"


def generate_patients():
    patients = []
    for _ in range(10):
        age = random.randint(20, 90)
        min_p = random.randint(50, 110)
        max_p = random.randint(90, 200)
        patients.append(Patient(age, min_p, max_p))
    return patients


def get_patients_by_status(patient_list, status):
    result = []
    for p in patient_list:
        if p.pressure_status() == status:
            result.append(p)
    return result


def exercise1():
    patients = generate_patients()

    print("TUTTI I PAZIENTI:")
    for p in patients:
        print(p)

    status = input("\nInserisci uno stato (Ipertensione, Normale, Ipotensione): ")

    filtered = get_patients_by_status(patients, status)
    print(f"\nPAZIENTI CON STATO {status}:")
    for p in filtered:
        print(p)

    print("\nPAZIENTI IN CONDIZIONI CRITICHE:")
    for p in patients:
        if p.is_critical():
            print(p)
