# Cognome Nome
# Esercizio 1 - Sistemi di Elaborazione 1
# Simulazione matricole dispari

import random


class Booking:
    """
    Classe che modella una prenotazione di una corsa taxi.
    """

    def __init__(self, name, driver, pax, bags, km):
        self.name = name
        self.driver = driver
        self.pax = pax
        self.bags = bags
        self.km = km

    def calculate_price(self):
        """
        Calcola il prezzo della corsa secondo la formula:
        Prezzo = 0.25 * km + 15 * pax + 10 * bags
        """
        return 0.25 * self.km + 15 * self.pax + 10 * self.bags

    def __repr__(self):
        """
        Rappresentazione testuale dell'oggetto Booking.
        """
        price = self.calculate_price()
        return (f"Nome: {self.name}, Autista: {self.driver}, "
                f"Persone: {self.pax}, Bagagli: {self.bags}, "
                f"Km: {self.km}, Prezzo: {price:.2f}€")


def read_booking():
    """
    Chiede all'utente il nome del cliente e genera casualmente
    gli altri dati della prenotazione.
    """
    name = input("Inserisci il nome del cliente: ")

    driver = random.choice(["Aldo", "Giovanni", "Giacomo"])
    pax = random.randint(2, 5)
    bags = random.randint(0, 5)
    km = random.uniform(10.0, 100.0)

    return Booking(name, driver, pax, bags, km)


def total_by_driver(bookings, driver_name):
    """
    Calcola il totale incassato da un determinato autista.
    """
    total = 0.0
    for b in bookings:
        if b.driver == driver_name:
            total += b.calculate_price()
    return total


def exercise1():
    """
    Funzione di collaudo dell'esercizio 1.
    """
    n = int(input("Quante corse vuoi inserire? "))

    bookings = []

    for _ in range(n):
        booking = read_booking()
        bookings.append(booking)
        print(booking)

    print("\nTotali per autista:")
    for driver in ["Aldo", "Giovanni", "Giacomo"]:
        total = total_by_driver(bookings, driver)
        print(f"{driver}: {total:.2f}€")


# Avvio del test
exercise1()
