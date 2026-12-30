# Cognome Nome
# Sistemi di Elaborazione 1 - DD/MM/2026

import random


def random_temperatures(n):
    """
    Restituisce una lista di n temperature casuali tra -10.0 e 40.0.
    """
    temps = []
    for _ in range(n):
        temps.append(round(random.uniform(-10.0, 40.0), 1))
    return temps


def count_climate_bands(temps):
    """
    Conta i giorni per fascia climatica:
    - posizione 0 → temperatura < 10
    - posizione 1 → temperatura tra 10 e 25 (inclusi)
    - posizione 2 → temperatura > 25
    """
    bands = [0, 0, 0]

    for t in temps:
        if t < 10:
            bands[0] += 1
        elif t <= 25:
            bands[1] += 1
        else:
            bands[2] += 1

    return bands


def extreme_days(temps):
    """
    Restituisce lista di tuple (indice, temperatura) per i giorni
    con temperatura uguale al massimo o al minimo della lista.
    """
    max_t = temps[0]
    min_t = temps[0]
    for t in temps:
        if t > max_t:
            max_t = t
        if t < min_t:
            min_t = t

    result = []
    for i in range(len(temps)):
        if temps[i] == max_t or temps[i] == min_t:
            result.append((i, temps[i]))

    return result


def exercise2():
    """
    Funzione di collaudo.
    """
    n = int(input("Inserisci il numero di giorni: "))

    temps = random_temperatures(n)
    print("\nLista temperature:", temps)

    bands = count_climate_bands(temps)
    print("Conteggio fasce [Freddo, Mite, Caldo]:", bands)

    extremes = extreme_days(temps)
    print("Giorni estremi (indice, temperatura):", extremes)


exercise2()
