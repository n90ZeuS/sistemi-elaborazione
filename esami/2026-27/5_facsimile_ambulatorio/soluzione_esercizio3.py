# Facsimile d'esame n. 5
# Soluzione dell'esercizio 3: Misurazioni e liste d'attesa (10 punti)

# ============================================================
# ESERCIZIO 3 — Misurazioni e liste d'attesa (algoritmi)
# ============================================================


# 3.1
def episodi_febbre(temperature: list[float]) -> int:
    episodi: int = 0
    in_febbre: bool = False
    for t in temperature:
        if t >= 37.5:
            if not in_febbre:
                episodi += 1
            in_febbre = True
        else:
            in_febbre = False
    return episodi


# 3.2
def senza_duplicati(codici: list[str]) -> list[str]:
    risultato: list[str] = []
    for codice in codici:
        presente: bool = False
        for gia in risultato:
            if gia == codice:
                presente = True
        if not presente:
            risultato.append(codice)
    return risultato


# 3.3
def ordina_per_priorita(attesa: list[tuple[str, int]]) -> list[tuple[str, int]]:
    ordinata: list[tuple[str, int]] = []
    for elemento in attesa:
        ordinata.append(elemento)
        i: int = len(ordinata) - 1
        while i > 0 and ordinata[i - 1][1] > ordinata[i][1]:
            temp: tuple[str, int] = ordinata[i]
            ordinata[i] = ordinata[i - 1]
            ordinata[i - 1] = temp
            i -= 1
    return ordinata


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio3.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    # 3.1
    print(episodi_febbre([36.8, 37.5, 38.1, 37.0, 36.9, 37.6, 36.5, 37.9, 38.0]))  # 3
    print(episodi_febbre([36.5, 36.9, 37.4]))  # 0
    print(episodi_febbre([38.0, 38.2, 37.9]))  # 1
    print(episodi_febbre([]))  # 0

    # 3.2
    print(senza_duplicati(["B2", "A1", "B2", "C3", "A1", "B2"]))  # ['B2', 'A1', 'C3']
    print(senza_duplicati(["X"]))  # ['X']
    print(senza_duplicati([]))  # []

    # 3.3
    attesa = [("Rossi", 3), ("Bianchi", 1), ("Verdi", 3), ("Neri", 2), ("Gallo", 1)]
    print(ordina_per_priorita(attesa))  # [('Bianchi', 1), ('Gallo', 1), ('Neri', 2), ('Rossi', 3), ('Verdi', 3)]
    print(attesa)  # [('Rossi', 3), ('Bianchi', 1), ('Verdi', 3), ('Neri', 2), ('Gallo', 1)]
    print(ordina_per_priorita([]))  # []


collaudo()
