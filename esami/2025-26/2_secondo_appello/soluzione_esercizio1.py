# Cognome Nome
# Sistemi di Elaborazione 1 - DD/MM/2026

import random


class Booking:
    """
    Classe che rappresenta una prenotazione alberghiera.
    """
    def __init__(self, room_type, nights, price_per_night):
        self.room_type = room_type
        self.nights = nights
        self.price_per_night = price_per_night

    def total_cost(self):
        """
        Calcola il costo totale della prenotazione.
        """
        return self.nights * self.price_per_night

    def category(self):
        """
        Restituisce la categoria della prenotazione in base al costo totale:
        - "Economy" se il costo totale è inferiore a 500€
        - "Standard" se il costo totale è compreso tra 500€ e 1500€ inclusi
        - "Premium" se il costo totale è superiore a 1500€
        """
        total = self.total_cost()
        if total < 500:
            return "Economy"
        elif total <= 1500:
            return "Standard"
        else:
            return "Premium"

    def apply_discount(self, discount_percentage):
        """
        Applica uno sconto percentuale al prezzo per notte.
        """
        self.price_per_night = self.price_per_night * (1 - discount_percentage / 100)

    def __repr__(self):
        """
        Rappresentazione testuale della prenotazione.
        """
        return (f"Camera: {self.room_type}, Notti: {self.nights}, "
                f"Prezzo/notte: {self.price_per_night:.2f}€, "
                f"Totale: {self.total_cost():.2f}€, Categoria: {self.category()}")


def generate_bookings():
    """
    Genera 10 prenotazioni con valori casuali.
    Il tipo di camera e il range di prezzo dipendono da un numero casuale.
    """
    bookings = []

    for _ in range(10):
        room_num = random.randint(1, 4)
        if room_num == 1:
            room_type = "Singola"
            price = random.uniform(40, 80)
        elif room_num == 2:
            room_type = "Doppia"
            price = random.uniform(70, 130)
        elif room_num == 3:
            room_type = "Suite"
            price = random.uniform(150, 300)
        else:
            room_type = "Familiare"
            price = random.uniform(100, 200)

        nights = random.randint(1, 14)
        bookings.append(Booking(room_type, nights, round(price, 2)))

    return bookings


def filter_bookings(booking_list, category, max_cost):
    """
    Restituisce le prenotazioni che appartengono alla categoria indicata
    e che hanno un costo totale minore o uguale a max_cost.
    """
    result = []
    for booking in booking_list:
        if booking.category() == category and booking.total_cost() <= max_cost:
            result.append(booking)
    return result


def exercise1():
    """
    Funzione di collaudo.
    """
    bookings = generate_bookings()

    print("TUTTE LE PRENOTAZIONI:\n")
    for booking in bookings:
        print(booking)

    categories = ["Economy", "Standard", "Premium"]
    print("\nCATEGORIE DISPONIBILI:")
    for c in categories:
        print("-", c)

    chosen = input("\nScegli una categoria: ")
    max_cost = float(input("Costo massimo (€): "))

    print(f"\nPRENOTAZIONI {chosen} CON COSTO <= {max_cost:.2f}€:\n")
    filtered = filter_bookings(bookings, chosen, max_cost)
    for booking in filtered:
        print(booking)

    # Applica uno sconto casuale tra 5% e 30% a ogni prenotazione
    for booking in bookings:
        discount = random.randint(5, 30)
        booking.apply_discount(discount)

    print(f"\nDOPO LO SCONTO - PRENOTAZIONI {chosen} CON COSTO <= {max_cost:.2f}€:\n")
    filtered = filter_bookings(bookings, chosen, max_cost)
    for booking in filtered:
        print(booking)


exercise1()
