# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 29/01/2024 - Esercizio 1

import random


class Dress:
    """
    Classe che rappresenta un capo di abbigliamento.
    """

    def __init__(self, name, price, category, giorni):
        self.name = name
        # Arrotondo il prezzo a due cifre decimali
        self.price = round(price, 2)
        self.category = category
        self.giorni = giorni

    def discount(self):
        """
        Calcola la percentuale di sconto in base ai giorni di giacenza.
        Sconto cumulativo del 20% ogni 10 giorni, massimo 80%.
        """
        # Calcolo quante decine di giorni sono trascorse
        steps = self.giorni // 10
        discount = steps * 0.2

        if discount > 0.8:
            discount = 0.8

        return discount

    def discounted_price(self):
        """
        Calcola il prezzo scontato usando la percentuale restituita da discount().
        """
        return round(self.price * (1 - self.discount()), 2)

    def __repr__(self):
        """
        Rappresentazione testuale dell'oggetto Dress.
        """
        return (f'Nome: "{self.name}", Prezzo: {self.price:.2f}€, '
                f'Categoria: "{self.category}", Giorni: {self.giorni}, '
                f'Sconto: {int(self.discount() * 100)}%, '
                f'Prezzo scontato: {self.discounted_price():.2f}€')


def insert_dress():
    """
    Crea e restituisce un oggetto Dress chiedendo alcuni dati all'utente
    e generando casualmente gli altri.
    """
    name = input("Inserisci il nome del capo: ")

    categories = ["Pantaloni", "Cappotti", "Jeans", "Camicie", "Magliette"]
    print("Categorie disponibili:", categories)
    category = input("Inserisci la categoria: ")

    # Prezzo casuale tra 4.90 e 99.90 con due decimali
    price = round(random.uniform(4.90, 99.90), 2)

    # Giorni casuali tra 0 e 59
    giorni = random.randint(0, 59)

    return Dress(name, price, category, giorni)


def get_discounted_list_by_category(dress_list, filter_category, min_percentage_discount):
    """
    Restituisce una lista di capi che appartengono alla categoria richiesta
    e hanno uno sconto >= min_percentage_discount.
    """
    result = []

    for dress in dress_list:
        if dress.category == filter_category and dress.discount() >= min_percentage_discount:
            result.append(dress)

    return result


def exercise1():
    """
    Funzione di collaudo dell'esercizio 1.
    """
    n = int(input("Quanti capi vuoi inserire? "))

    dresses = []

    for _ in range(n):
        d = insert_dress()
        dresses.append(d)

    print("\n--- Tutti i capi inseriti ---")
    for d in dresses:
        print(d)

    filter_category = input("\nInserisci la categoria da filtrare: ")
    min_discount = float(input("Inserisci lo sconto minimo (es. 0.4 per 40%): "))

    filtered = get_discounted_list_by_category(dresses, filter_category, min_discount)

    print("\n--- Capi filtrati ---")
    for d in filtered:
        print(d)


exercise1()
