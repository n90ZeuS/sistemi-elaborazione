# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 16/07/2024 - Esercizio 1

import random


class Application:
    """
    Classe che rappresenta una candidatura ad un appalto pubblico.
    """

    def __init__(self, name, offer, score):
        self.name = name
        self.offer = offer
        self.score = score

    def __repr__(self):
        """
        Rappresentazione testuale della candidatura.
        """
        return f"Offerente: {self.name}, Offerta: {self.offer:.2f}€, Punteggio: {self.score}/100"


def register_application(name):
    """
    Costruisce e restituisce un oggetto Application.
    - nome fornito come parametro
    - offerta economica casuale tra 0 e 10000
    - punteggio casuale tra 20 e 100
    """
    offer = round(random.uniform(0, 10000), 2)
    score = random.randint(20, 100)

    return Application(name, offer, score)


def get_winner(applications, min_score):
    """
    Restituisce la candidatura vincente:
    quella con l'offerta economica MINORE
    tra quelle con punteggio >= min_score.
    """
    winner = None

    for app in applications:
        if app.score >= min_score:
            if winner is None or app.offer < winner.offer:
                winner = app

    return winner


def offer_variance(applications):
    """
    Calcola la varianza delle offerte economiche.
    Formula: media degli scarti quadratici dalla media.
    """
    n = len(applications)

    # Calcolo media
    total = 0.0
    for app in applications:
        total += app.offer
    mean = total / n

    # Calcolo varianza
    var = 0.0
    for app in applications:
        diff = app.offer - mean
        var += diff * diff

    return var / n


def exercise1():
    """
    Funzione di collaudo dell'esercizio 1.
    """
    applications = []

    print("Inserisci 5 candidature:")
    for _ in range(5):
        name = input("Nome offerente: ")
        applications.append(register_application(name))

    print("\n--- Candidature inserite ---")
    for app in applications:
        print(app)

    winner = get_winner(applications, 50)
    if winner is not None:
        print("Vincitore:", winner)
    else:
        print("Nessuna candidatura valida.")

    print(f"Varianza delle offerte: {offer_variance(applications):.2f}")


exercise1()
