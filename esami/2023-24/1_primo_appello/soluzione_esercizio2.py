# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 29/01/2024 - Esercizio 2

import random


def equipotence(list_a, list_b):
    """
    Confronta due liste e restituisce:
    0  se sono equipotenti
    1  se list_a è più potente
    -1 se list_b è più potente
    """
    count_a = 0
    count_b = 0

    # Le liste hanno lunghezza uguale 
    for i in range(len(list_a)):
        if list_a[i] > list_b[i]:
            count_a += 1
        elif list_b[i] > list_a[i]:
            count_b += 1

    if count_a == count_b:
        return 0
    elif count_a > count_b:
        return 1
    else:
        return -1


def exercise2():
    """
    Funzione di collaudo dell'esercizio 2.
    """
    list_a = []
    list_b = []

    # Generazione casuale delle due liste
    for _ in range(6):
        list_a.append(random.randint(-10, 10))
        list_b.append(random.randint(-10, 10))

    print("Lista A:", list_a)
    print("Lista B:", list_b)

    result = equipotence(list_a, list_b)

    if result == 0:
        print("Le due liste sono equipotenti.")
    elif result == 1:
        print("La lista A è più potente della lista B.")
    else:
        print("La lista B è più potente della lista A.")


exercise2()
