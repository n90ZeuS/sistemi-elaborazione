# Cognome Nome
# Sistemi di Elaborazione 1 - 03/09/2026

import random


def random_delivery_times(n):
    """
    Restituisce una lista di n tempi di consegna casuali (interi) tra 1 e 15.
    """
    times = []
    for _ in range(n):
        times.append(random.randint(1, 15))
    return times


def count_delay_bands(times):
    """
    Conta le consegne per fascia:
    - posizione 0 → tempo <= 3 giorni
    - posizione 1 → tempo tra 4 e 7 giorni (inclusi)
    - posizione 2 → tempo > 7 giorni
    """
    bands = [0, 0, 0]

    for t in times:
        if t <= 3:
            bands[0] += 1
        elif t <= 7:
            bands[1] += 1
        else:
            bands[2] += 1

    return bands


def above_average(times):
    """
    Restituisce lista di tuple (indice, tempo) per le consegne
    con tempo strettamente maggiore della media.
    """
    total = 0
    n = 0
    for t in times:
        total += t
        n += 1

    if n == 0:
        return []

    average = total / n

    result = []
    for i in range(len(times)):
        if times[i] > average:
            result.append((i, times[i]))

    return result


def exercise2():
    """
    Funzione di collaudo.
    """
    n = int(input("Inserisci il numero di consegne: "))

    times = random_delivery_times(n)
    print("\nLista tempi di consegna:", times)

    bands = count_delay_bands(times)
    print("Conteggio fasce [Veloci, Medie, Lente]:", bands)

    slow = above_average(times)
    print("Consegne sopra la media (indice, tempo):", slow)


exercise2()
