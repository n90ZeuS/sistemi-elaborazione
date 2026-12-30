# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 25/06/2024 - Esercizio 1


class Movement:
    """
    Classe che rappresenta una spesa (movimento).
    """

    def __init__(self, description, category, cost):
        self.description = description
        self.category = category
        self.cost = cost

    def __repr__(self):
        """
        Rappresentazione testuale del movimento.
        """
        return f"Descrizione: {self.description}, Categoria: {self.category}, Costo: {self.cost:.2f}€"


def register_movement():
    """
    Costruisce e restituisce un oggetto Movement.
    - descrizione inserita dall'utente
    - categoria scelta tra 4 opzioni
    - costo inserito dall'utente (non negativo)
    """
    description = input("Inserisci la descrizione della spesa: ")

    categories = ["Divertimento", "Viaggi", "Spese mediche", "Altro"]
    print("Categorie disponibili:", categories)
    category = input("Inserisci la categoria: ")

    # Controllo costo non negativo
    cost = -1
    while cost < 0:
        cost = float(input("Inserisci il costo: "))
        if cost < 0:
            print("Costo negativo non valido. Reinserire.")

    return Movement(description, category, cost)


def get_balance(movements):
    """
    Restituisce la somma dei costi di tutti i movimenti.
    """
    total = 0.0
    for m in movements:
        total += m.cost
    return total


def print_cost_by_category(movements):
    """
    Stampa la percentuale di costo per ciascuna categoria sul totale.
    """
    total = get_balance(movements)

    categories = ["Divertimento", "Viaggi", "Spese mediche", "Altro"]
    costs = {cat: 0.0 for cat in categories}

    for m in movements:
        costs[m.category] += m.cost

    for cat in categories:
        if total > 0:
            percentage = (costs[cat] / total) * 100
        else:
            percentage = 0
        print(f"{cat}: {int(percentage)}%")


def get_max_by_category(movements, category):
    """
    Mostra la spesa massima di una categoria con descrizione.
    """
    max_movement = None

    for m in movements:
        if m.category == category:
            if max_movement is None or m.cost > max_movement.cost:
                max_movement = m

    if max_movement is not None:
        print(f"{max_movement.description}, {max_movement.cost:.2f}€")
    else:
        print("Nessuna spesa per questa categoria.")


def exercise1():
    """
    Funzione di collaudo dell'esercizio 1.
    """
    movements = []

    print("Inserisci 5 spese:")
    for _ in range(5):
        movements.append(register_movement())

    print("\n--- Tutti i movimenti ---")
    for m in movements:
        print(m)

    total = get_balance(movements)
    print(f"\nTotale spese: {total:.2f}€")

    print("\n--- Percentuale per categoria ---")
    print_cost_by_category(movements)

    print("\n--- Spesa massima per categoria ---")
    for cat in ["Divertimento", "Viaggi", "Spese mediche", "Altro"]:
        print(cat + ": ", end="")
        get_max_by_category(movements, cat)


exercise1()
