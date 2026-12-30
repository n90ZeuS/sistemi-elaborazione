# Cognome Nome
# Esercizio 2 - Sistemi di Elaborazione 1
# Simulazione matricole dispari

import random


def random_list(n):
    """
    Restituisce una lista di n numeri interi casuali
    compresi tra 0 e 9 (estremi inclusi).
    """
    result = []
    for _ in range(n):
        result.append(random.randint(0, 9))
    return result


def is_reverse(list_a, list_b):
    """
    Ritorna True se list_b è l'inverso di list_a, False altrimenti.
    """
    if len(list_a) != len(list_b):
        return False

    n = len(list_a)
    for i in range(n):
        if list_a[i] != list_b[n - 1 - i]:
            return False

    return True


def count_reverse_differences(list_a, list_b):
    """
    Confronta list_a con list_b letta al contrario e
    restituisce il numero di elementi diversi.
    Se le liste hanno lunghezza diversa, ritorna -1.
    """
    if len(list_a) != len(list_b):
        return -1

    count = 0
    n = len(list_a)

    for i in range(n):
        if list_a[i] != list_b[n - 1 - i]:
            count += 1

    return count


def exercise2():
    """
    Funzione di collaudo che testa i casi richiesti.
    """
    tests = [
        ([1, 2, 3], [3, 2, 1]),
        ([1, 2, 3], [3, 2, 4]),
        ([1, 2, 3], [4, 5, 6]),
        ([1, 2, 3], [4, 3, 2, 1])
    ]

    for a, b in tests:
        print(f"{a} e {b} -> {count_reverse_differences(a, b)}")


# Avvio del test
exercise2()
