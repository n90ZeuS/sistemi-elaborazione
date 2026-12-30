# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 25/06/2024 - Esercizio 2

import random


def less_then_value(lst, value):
    """
    Restituisce la sottolista dei valori strettamente inferiori a value.
    """
    result = []
    for x in lst:
        if x < value:
            result.append(x)
    return result


def average_distance(lst, value):
    """
    Calcola la distanza media tra ciascun elemento della lista e value.
    """
    total = 0.0
    for x in lst:
        total += abs(x - value)

    return total / len(lst)


def less_then_value_percentage(lst, value):
    """
    Restituisce la percentuale di elementi della lista
    strettamente inferiori a value.
    """
    count = 0
    for x in lst:
        if x < value:
            count += 1

    return (count / len(lst)) * 100


def exercise2():
    """
    Funzione di collaudo dell'esercizio 2.
    """
    lst = []
    for _ in range(10):
        lst.append(random.randint(-10, 10))

    value = random.randint(-10, 10)

    print("Lista:", lst)
    print("Valore:", value)

    print("Valori minori:", less_then_value(lst, value))
    print("Distanza media:", average_distance(lst, value))
    print(f"Percentuale valori minori: {int(less_then_value_percentage(lst, value))}%")


exercise2()
