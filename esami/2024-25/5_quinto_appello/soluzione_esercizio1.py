# Cognome Nome
# Sistemi di Elaborazione 1 - 25/06/2025

import random

class Event:
    """
    Classe che rappresenta un evento di viaggio.
    """
    def __init__(self, name, date, participants, ticket_price):
        self.name = name
        self.date = date  # formato "GG-MM-AAAA"
        self.participants = participants
        self.ticket_price = ticket_price

    def total_profit(self):
        """
        Calcola il profitto totale dell'evento.
        """
        return self.participants * self.ticket_price

    def __repr__(self):
        """
        Rappresentazione testuale dell'evento.
        """
        return (f"Nome: {self.name}, Data: {self.date}, Invitati: {self.participants}, "
                f"Costo biglietto: {self.ticket_price:.2f}€, Profitto: {self.total_profit():.2f}€")


def generate_events():
    """
    Genera 10 eventi con valori casuali senza usare datetime.
    Le date sono generate come stringhe GG-MM-AAAA.
    """
    names = ["Concerto di Natale", "Festival Jazz", "Fiera del Libro", "Mostra d'Arte", "Evento Sportivo"]
    events = []
    year = 2025

    for _ in range(10):
        name = random.choice(names)
        day = random.randint(1, 28)    # limita a 28 per evitare problemi con febbraio ma si potevano aggiugnere dei controlli
        month = random.randint(1, 12)
        date = f"{day:02d}-{month:02d}-{year}"
        participants = random.randint(50, 1000)
        ticket_price = round(random.uniform(10, 50), 2)
        events.append(Event(name, date, participants, ticket_price))

    return events


def filter_by_partecipants(event_list, min_partecipants):
    """
    Restituisce solo gli eventi con almeno min_partecipants partecipanti.
    """
    result = []
    for event in event_list:
        if event.participants >= min_partecipants:
            result.append(event)
    return result


def filter_by_profit(event_list, min_profit):
    """
    Restituisce solo gli eventi con profitto >= min_profit.
    """
    result = []
    for event in event_list:
        if event.total_profit() >= min_profit:
            result.append(event)
    return result


def filter_by_partecipants_and_profit(event_list, min_partecipants, min_profit):
    """
    Filtra gli eventi che rispettano entrambi i criteri.
    """
    filtered_by_participants = filter_by_partecipants(event_list, min_partecipants)
    filtered_final = filter_by_profit(filtered_by_participants, min_profit)
    return filtered_final


def exercise1():
    """
    Funzione di collaudo.
    """
    events = generate_events()

    print("EVENTI GENERATI:\n")
    for event in events:
        print(event)

    min_partecipants = int(input("\nNumero minimo di partecipanti: "))
    min_profit = float(input("Profitto minimo (€): "))

    print("\nEVENTI FILTRATI PER PARTECIPANTI:")
    for event in filter_by_partecipants(events, min_partecipants):
        print(event)

    print("\nEVENTI FILTRATI PER PROFITTO:")
    for event in filter_by_profit(events, min_profit):
        print(event)

    print("\nEVENTI FILTRATI PER PARTECIPANTI E PROFITTO:")
    for event in filter_by_partecipants_and_profit(events, min_partecipants, min_profit):
        print(event)


exercise1()
