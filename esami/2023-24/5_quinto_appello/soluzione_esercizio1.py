# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 09/09/2024 - Esercizio 1

import random


class Flight:
    """
    Classe che rappresenta un volo aereo.
    Ogni volo è caratterizzato da:
    - aeroporto di partenza
    - aeroporto di arrivo
    - prezzo
    """

    def __init__(self, departure, arrival, price):
        self.departure = departure
        self.arrival = arrival
        self.price = price

    def __repr__(self):
        """
        Permette di stampare un oggetto Flight usando print().
        """
        return f"Volo da {self.departure} a {self.arrival}, Prezzo: {self.price}€"


def random_flight():
    """
    Genera e restituisce un volo casuale.
    Partenza e arrivo sono scelti tra 4 città.
    Il prezzo è un numero intero tra 49 e 2000.
    """
    airports = ["Roma", "Tokyo", "Parigi", "Londra"]

    departure = airports[random.randint(0, 3)]
    arrival = airports[random.randint(0, 3)]
    price = random.randint(49, 2000)

    return Flight(departure, arrival, price)


def search(flights, departure, arrival):
    """
    Restituisce una lista di voli che partono da 'departure'
    e arrivano a 'arrival'.
    """
    result = []

    for flight in flights:
        if flight.departure == departure and flight.arrival == arrival:
            result.append(flight)

    return result


def min_price(flights, departure, arrival):
    """
    Restituisce il prezzo minimo tra i voli compatibili
    senza usare la funzione min().
    """
    best_price = None

    for flight in flights:
        if flight.departure == departure and flight.arrival == arrival:
            if best_price is None or flight.price < best_price:
                best_price = flight.price

    return best_price


def exercise1():
    """
    Funzione di collaudo dell'esercizio 1.
    Permette all'utente di specificare partenza e arrivo,
    stampa i voli trovati e il miglior prezzo.
    """
    flights = []

    # Generazione di 50 voli casuali
    for i in range(50):
        flights.append(random_flight())

    print("TUTTI I VOLI:\n")
    for flight in flights:
        print(flight)

    # Input utente
    dep = input("\nInserisci aeroporto di partenza: ")
    arr = input("Inserisci aeroporto di arrivo: ")

    print(f"\nVOLI DA {dep} A {arr}:\n")
    found = search(flights, dep, arr)

    for flight in found:
        print(flight)

    price = min_price(flights, dep, arr)
    if price is not None:
        print(f"MIGLIOR PREZZO: {price}€")
    else:
        print("Nessun volo disponibile.")


exercise1()
