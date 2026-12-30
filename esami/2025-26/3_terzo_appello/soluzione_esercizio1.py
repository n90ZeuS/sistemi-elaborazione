# Cognome Nome
# Sistemi di Elaborazione 1 - DD/MM/2026

import random


class Vehicle:
    """
    Classe che rappresenta un veicolo a noleggio.
    """
    def __init__(self, category, days, daily_rate):
        self.category = category
        self.days = days
        self.daily_rate = daily_rate

    def total_price(self):
        """
        Calcola il costo totale del noleggio.
        """
        return self.days * self.daily_rate

    def rental_class(self):
        """
        Restituisce la classe del noleggio in base al costo totale:
        - "Base" se il costo totale è inferiore a 200€
        - "Plus" se il costo totale è compreso tra 200€ e 800€ inclusi
        - "Gold" se il costo totale è superiore a 800€
        """
        total = self.total_price()
        if total < 200:
            return "Base"
        elif total <= 800:
            return "Plus"
        else:
            return "Gold"

    def apply_fuel_surcharge(self, percentage):
        """
        Applica un sovrapprezzo carburante percentuale alla tariffa giornaliera.
        """
        self.daily_rate = self.daily_rate * (1 + percentage / 100)

    def __repr__(self):
        """
        Rappresentazione testuale del veicolo.
        """
        return (f"Categoria: {self.category}, Giorni: {self.days}, "
                f"Tariffa: {self.daily_rate:.2f}€, "
                f"Totale: {self.total_price():.2f}€, Classe: {self.rental_class()}")


def generate_vehicles():
    """
    Genera 10 veicoli con valori casuali.
    """
    vehicles = []

    for _ in range(10):
        cat_num = random.randint(1, 4)
        if cat_num == 1:
            category = "Economy"
            rate = random.uniform(30, 60)
        elif cat_num == 2:
            category = "SUV"
            rate = random.uniform(50, 100)
        elif cat_num == 3:
            category = "Luxury"
            rate = random.uniform(100, 200)
        else:
            category = "Furgone"
            rate = random.uniform(70, 140)

        days = random.randint(1, 30)
        vehicles.append(Vehicle(category, days, round(rate, 2)))

    return vehicles


def filter_vehicles(vehicle_list, rclass, max_price):
    """
    Restituisce i veicoli della classe indicata con costo totale <= max_price.
    """
    result = []
    for v in vehicle_list:
        if v.rental_class() == rclass and v.total_price() <= max_price:
            result.append(v)
    return result


def exercise1():
    """
    Funzione di collaudo.
    """
    vehicles = generate_vehicles()

    print("TUTTI I VEICOLI:\n")
    for v in vehicles:
        print(v)

    classes = ["Base", "Plus", "Gold"]
    print("\nCLASSI DISPONIBILI:")
    for c in classes:
        print("-", c)

    chosen = input("\nScegli una classe: ")
    max_price = float(input("Costo massimo (€): "))

    print(f"\nVEICOLI {chosen} CON COSTO <= {max_price:.2f}€:\n")
    filtered = filter_vehicles(vehicles, chosen, max_price)
    for v in filtered:
        print(v)

    for v in vehicles:
        surcharge = random.randint(5, 20)
        v.apply_fuel_surcharge(surcharge)

    print(f"\nDOPO IL SOVRAPPREZZO - VEICOLI {chosen} CON COSTO <= {max_price:.2f}€:\n")
    filtered = filter_vehicles(vehicles, chosen, max_price)
    for v in filtered:
        print(v)


exercise1()
