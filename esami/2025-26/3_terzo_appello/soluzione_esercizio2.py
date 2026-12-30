# Cognome Nome
# Sistemi di Elaborazione 1 - DD/MM/2026

import random


def random_grades(n):
    """
    Restituisce una lista di n voti casuali tra 18 e 30.
    """
    grades = []
    for _ in range(n):
        grades.append(random.randint(18, 30))
    return grades


def count_grade_bands(grades):
    """
    Conta i voti per fascia:
    - posizione 0 → voti 18-23 (Sufficienti)
    - posizione 1 → voti 24-27 (Buoni)
    - posizione 2 → voti 28-30 (Ottimi)
    """
    bands = [0, 0, 0]

    for g in grades:
        if g <= 23:
            bands[0] += 1
        elif g <= 27:
            bands[1] += 1
        else:
            bands[2] += 1

    return bands


def top_band(grades):
    """
    Restituisce la fascia (o le fasce) più frequente/i.
    """
    counts = count_grade_bands(grades)
    labels = ["Sufficienti", "Buoni", "Ottimi"]

    max_value = counts[0]
    for value in counts:
        if value > max_value:
            max_value = value

    result = []
    for i in range(3):
        if counts[i] == max_value:
            result.append(labels[i])

    return result


def exercise2():
    """
    Funzione di collaudo.
    """
    n = int(input("Inserisci il numero di voti: "))

    grades = random_grades(n)
    print("\nLista voti:", grades)

    bands = count_grade_bands(grades)
    print("Conteggio fasce [Sufficienti, Buoni, Ottimi]:", bands)

    top = top_band(grades)
    print("Fascia/e più frequente/i:", top)


exercise2()
