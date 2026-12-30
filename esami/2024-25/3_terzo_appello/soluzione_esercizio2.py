# Cognome Nome
# Sistemi di Elaborazione 1 - 25/06/2025

import random


def generate_numbers(n):
    """
    Genera una lista di n numeri casuali tra 1 e 100.
    """
    numbers = []

    for _ in range(n):
        numbers.append(random.randint(1, 100))

    return numbers


def count_even_odd(numbers):
    """
    Conta quanti numeri pari e dispari sono presenti nella lista.
    """
    even = 0
    odd = 0

    for num in numbers:
        if num % 2 == 0:
            even += 1
        else:
            odd += 1

    return [even, odd]


def most_frequent_parity(numbers):
    """
    Determina se sono più frequenti i numeri pari, dispari o se sono uguali.
    """
    counts = count_even_odd(numbers)

    if counts[0] > counts[1]:
        return "even"
    elif counts[1] > counts[0]:
        return "odd"
    else:
        return "equal"


def exercise2():
    """
    Funzione di collaudo.
    """
    n = int(input("Inserisci n: "))
    numbers = generate_numbers(n)

    print("\nLISTA GENERATA:")
    print(numbers)

    print("\nPARI E DISPARI:")
    print(count_even_odd(numbers))

    print("\nPARITÀ PIÙ FREQUENTE:")
    print(most_frequent_parity(numbers))


exercise2()
