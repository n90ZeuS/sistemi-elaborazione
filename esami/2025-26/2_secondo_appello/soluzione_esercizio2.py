# Cognome Nome
# Sistemi di Elaborazione 1 - DD/MM/2026

def find_divisors(num):
    """
    Restituisce la lista dei divisori di num.
    Es: find_divisors(12) -> [1, 2, 3, 4, 6, 12]
    Es: find_divisors(7)  -> [1, 7]
    """
    divisors = []
    for i in range(1, num + 1):
        if num % i == 0:
            divisors.append(i)
    return divisors


def factorize(num):
    """
    Restituisce la lista dei fattori primi di num.
    Es: factorize(12) -> [2, 2, 3]
    Es: factorize(7)  -> [7]
    """
    factors = []
    d = 2
    while num > 1:
        while num % d == 0:
            factors.append(d)
            num = num // d
        d = d + 1
    return factors


def exercise2():
    """
    Funzione di collaudo.
    """
    num = int(input("Inserisci un numero intero maggiore di 1: "))

    print(f"\nDIVISORI DI {num}:")
    print(find_divisors(num))

    print(f"\nFATTORIZZAZIONE IN NUMERI PRIMI DI {num}:")
    print(factorize(num))


exercise2()
