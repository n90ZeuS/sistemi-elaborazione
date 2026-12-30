# Cognome Nome
# Sistemi di Elaborazione 1 - 07/02/2025

import random


def random_data_list(n):
    """
    Genera una lista di n numeri casuali tra 0 e 99.
    """
    data = []
    for _ in range(n):
        data.append(random.randint(0, 99))
    return data


def count_occurrences(data_list):
    """
    Conta le occorrenze di ciascun numero da 0 a 99.
    """

    count_list = [0] * 100

    for value in data_list:
        count_list[value] += 1

    return count_list


def top_occurrences(data_list):
    """
    Restituisce il numero (o i numeri) più frequenti.
    """
    counts = count_occurrences(data_list)

    max_count = 0
    for c in counts:
        if c > max_count:
            max_count = c

    result = []
    for i in range(100):
        if counts[i] == max_count:
            result.append(i)

    return result


def exercise2():
    """
    Funzione di collaudo.
    """
    n = int(input("Inserisci n: "))
    data = random_data_list(n)

    print("\nLISTA GENERATA:")
    print(data)

    print("\nOCCORRENZE:")
    counts = count_occurrences(data)
    print(counts)

    print("\nVALORI PIÙ FREQUENTI:")
    print(top_occurrences(data))


exercise2()
