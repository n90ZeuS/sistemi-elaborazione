# Cognome Nome
# Sistemi di Elaborazione 1 - 15/07/2025

import random

def generate_random_list(n):
    """
    Genera una lista di n numeri casuali tra 2 e 100.
    """
    numbers = []
    for _ in range(n):
        numbers.append(random.randint(2, 100))
    return numbers


def is_prime(num):
    """
    Verifica se un numero è primo.
    """
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


def count_primes(numbers):
    """
    Conta quanti numeri della lista sono primi.
    """
    count = 0
    for num in numbers:
        if is_prime(num):
            count += 1
    return count


def exercise2():
    """
    Funzione di collaudo.
    """
    n = int(input("Inserisci il numero di elementi della lista: "))
    numbers = generate_random_list(n)

    print("\nLISTA GENERATA:")
    print(numbers)

    prime_count = count_primes(numbers)

    print("\nNUMERO DI NUMERI PRIMI:")
    print(prime_count)


exercise2()
