# Cognome Nome
# Sistemi di Elaborazione 1 - 03/09/2026

import random


class Shipment:
    """
    Classe che rappresenta una spedizione di un pacco.
    """
    def __init__(self, zone, weight, rate_per_kg):
        self.zone = zone
        self.weight = weight
        self.rate_per_kg = rate_per_kg

    def total_cost(self):
        """
        Calcola il costo totale della spedizione.
        """
        return self.weight * self.rate_per_kg

    def service_level(self):
        """
        Restituisce il livello di servizio in base al costo totale:
        - "Standard" se costo < 50€
        - "Express" se costo compreso tra 50€ e 250€ inclusi
        - "Priority" se costo > 250€
        """
        c = self.total_cost()
        if c < 50:
            return "Standard"
        elif c <= 250:
            return "Express"
        else:
            return "Priority"

    def apply_fuel_fee(self, percentage):
        """
        Applica un supplemento carburante percentuale alla tariffa al kg.
        """
        self.rate_per_kg = self.rate_per_kg * (1 + percentage / 100)

    def __repr__(self):
        """
        Rappresentazione testuale della spedizione.
        """
        return (f"Zona: {self.zone}, Peso: {self.weight:.2f} kg, "
                f"Tariffa: {self.rate_per_kg:.2f}€/kg, "
                f"Totale: {self.total_cost():.2f}€, Servizio: {self.service_level()}")


def generate_shipments():
    """
    Genera 10 spedizioni con valori casuali.
    """
    shipments = []

    for _ in range(10):
        zone_num = random.randint(1, 4)
        if zone_num == 1:
            zone = "Locale"
            rate = random.uniform(0.80, 1.50)
        elif zone_num == 2:
            zone = "Nazionale"
            rate = random.uniform(1.50, 3.00)
        elif zone_num == 3:
            zone = "Europa"
            rate = random.uniform(3.00, 6.00)
        else:
            zone = "Intercontinentale"
            rate = random.uniform(6.00, 12.00)

        weight = round(random.uniform(0.5, 60.0), 2)
        shipments.append(Shipment(zone, weight, round(rate, 2)))

    return shipments


def filter_shipments(shipment_list, level, max_cost):
    """
    Restituisce le spedizioni con livello di servizio indicato e costo <= max_cost.
    """
    result = []
    for s in shipment_list:
        if s.service_level() == level and s.total_cost() <= max_cost:
            result.append(s)
    return result


def exercise1():
    """
    Funzione di collaudo.
    """
    shipments = generate_shipments()

    print("TUTTE LE SPEDIZIONI:\n")
    for s in shipments:
        print(s)

    levels = ["Standard", "Express", "Priority"]
    print("\nLIVELLI DI SERVIZIO DISPONIBILI:")
    for l in levels:
        print("-", l)

    chosen = input("\nScegli un livello di servizio: ")
    max_cost = float(input("Costo massimo (€): "))

    print(f"\nSPEDIZIONI {chosen} CON COSTO <= {max_cost:.2f}€:\n")
    filtered = filter_shipments(shipments, chosen, max_cost)
    for s in filtered:
        print(s)

    for s in shipments:
        fee = random.randint(5, 25)
        s.apply_fuel_fee(fee)

    print(f"\nDOPO IL SUPPLEMENTO CARBURANTE - SPEDIZIONI {chosen} CON COSTO <= {max_cost:.2f}€:\n")
    filtered = filter_shipments(shipments, chosen, max_cost)
    for s in filtered:
        print(s)


exercise1()
