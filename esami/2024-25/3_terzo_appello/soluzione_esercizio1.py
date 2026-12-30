# Cognome Nome
# Sistemi di Elaborazione 1 - 25/06/2025

import random


class Trip:
    """
    Classe che rappresenta un viaggio a catalogo.
    """

    def __init__(self, destinazione, durata, costo):
        self.destinazione = destinazione
        self.durata = durata
        self.costo = costo

    def daily_cost(self):
        """
        Calcola e restituisce il costo giornaliero del viaggio.
        """
        return self.costo / self.durata

    def __repr__(self):
        """
        Rappresentazione testuale del viaggio.
        """
        return (f"Destinazione: {self.destinazione}, "
                f"Durata: {self.durata} giorni, "
                f"Costo: {self.costo:.2f}€, "
                f"Costo giornaliero: {self.daily_cost():.2f}€")


def generate_trips():
    """
    Genera e restituisce una lista di 10 viaggi casuali.
    """
    destinations = ["Giappone", "Canada", "Islanda", "Australia", "Perù"]
    trips = []

    for _ in range(10):
        dest = random.choice(destinations)
        days = random.randint(5, 21)
        daily_price = random.randint(100, 300)
        cost = daily_price * days

        trips.append(Trip(dest, days, cost))

    return trips


def filter_trip_by_days(trip_list, from_days, to_days):
    """
    Restituisce i viaggi con durata compresa tra from_days e to_days (inclusi).
    """
    result = []

    for trip in trip_list:
        if from_days <= trip.durata <= to_days:
            result.append(trip)

    return result


def filter_trip_by_cost(trip_list, max_cost):
    """
    Restituisce i viaggi con costo minore o uguale a max_cost.
    """
    result = []

    for trip in trip_list:
        if trip.costo <= max_cost:
            result.append(trip)

    return result


def filter_trip_by_cost_and_days(trip_list, max_cost, from_days, to_days):
    """
    Filtra i viaggi usando le funzioni precedenti.
    """
    filtered_by_days = filter_trip_by_days(trip_list, from_days, to_days)
    filtered_final = filter_trip_by_cost(filtered_by_days, max_cost)

    return filtered_final


def exercise1():
    """
    Funzione di collaudo.
    """
    trips = generate_trips()

    print("TUTTI I VIAGGI:\n")
    for trip in trips:
        print(trip)

    from_days = int(input("\nDurata minima (giorni): "))
    to_days = int(input("Durata massima (giorni): "))
    max_cost = float(input("Costo massimo (€): "))

    print("\nVIAGGI PER DURATA:")
    for trip in filter_trip_by_days(trips, from_days, to_days):
        print(trip)

    print("\nVIAGGI PER COSTO:")
    for trip in filter_trip_by_cost(trips, max_cost):
        print(trip)

    print("\nVIAGGI PER COSTO E DURATA:")
    for trip in filter_trip_by_cost_and_days(trips, max_cost, from_days, to_days):
        print(trip)


exercise1()
