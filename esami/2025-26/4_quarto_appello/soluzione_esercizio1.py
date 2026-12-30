# Cognome Nome
# Sistemi di Elaborazione 1 - DD/MM/2026

import random


class Event:
    """
    Classe che rappresenta un evento sportivo.
    """
    def __init__(self, sport, seats_sold, seat_price):
        self.sport = sport
        self.seats_sold = seats_sold
        self.seat_price = seat_price

    def revenue(self):
        """
        Calcola l'incasso totale dell'evento.
        """
        return self.seats_sold * self.seat_price

    def popularity(self):
        """
        Restituisce la popolarità dell'evento in base all'incasso:
        - "Bassa" se incasso < 2000€
        - "Media" se incasso compreso tra 2000€ e 10000€ inclusi
        - "Alta" se incasso > 10000€
        """
        r = self.revenue()
        if r < 2000:
            return "Bassa"
        elif r <= 10000:
            return "Media"
        else:
            return "Alta"

    def apply_tax(self, percentage):
        """
        Applica una maggiorazione fiscale percentuale al prezzo a posto.
        """
        self.seat_price = self.seat_price * (1 + percentage / 100)

    def __repr__(self):
        """
        Rappresentazione testuale dell'evento.
        """
        return (f"Sport: {self.sport}, Posti: {self.seats_sold}, "
                f"Prezzo: {self.seat_price:.2f}€, "
                f"Incasso: {self.revenue():.2f}€, Popolarità: {self.popularity()}")


def generate_events():
    """
    Genera 10 eventi con valori casuali.
    """
    events = []

    for _ in range(10):
        sport_num = random.randint(1, 4)
        if sport_num == 1:
            sport = "Tennis"
            price = random.uniform(15, 40)
        elif sport_num == 2:
            sport = "Calcio"
            price = random.uniform(20, 60)
        elif sport_num == 3:
            sport = "Basket"
            price = random.uniform(25, 80)
        else:
            sport = "Concerto"
            price = random.uniform(50, 150)

        seats = random.randint(50, 500)
        events.append(Event(sport, seats, round(price, 2)))

    return events


def filter_events(event_list, pop, min_revenue):
    """
    Restituisce gli eventi con popolarità indicata e incasso >= min_revenue.
    """
    result = []
    for e in event_list:
        if e.popularity() == pop and e.revenue() >= min_revenue:
            result.append(e)
    return result


def exercise1():
    """
    Funzione di collaudo.
    """
    events = generate_events()

    print("TUTTI GLI EVENTI:\n")
    for e in events:
        print(e)

    pops = ["Bassa", "Media", "Alta"]
    print("\nPOPOLARITÀ DISPONIBILI:")
    for p in pops:
        print("-", p)

    chosen = input("\nScegli una popolarità: ")
    min_rev = float(input("Incasso minimo (€): "))

    print(f"\nEVENTI {chosen} CON INCASSO >= {min_rev:.2f}€:\n")
    filtered = filter_events(events, chosen, min_rev)
    for e in filtered:
        print(e)

    for e in events:
        tax = random.randint(5, 22)
        e.apply_tax(tax)

    print(f"\nDOPO LA TASSAZIONE - EVENTI {chosen} CON INCASSO >= {min_rev:.2f}€:\n")
    filtered = filter_events(events, chosen, min_rev)
    for e in filtered:
        print(e)


exercise1()
