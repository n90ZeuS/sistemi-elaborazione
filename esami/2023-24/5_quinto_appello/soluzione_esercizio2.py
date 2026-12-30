# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 09/09/2024 - Esercizio 2

import random


def dna_list(n):
    """
    Genera e restituisce una lista di n geni
    scegliendo tra A, C, G, T.
    """
    dna = []
    genes = ['A', 'C', 'G', 'T']

    for _ in range(n):
        dna.append(genes[random.randint(0, 3)])

    return dna


def count(dna):
    """
    Conta il numero di occorrenze di A, C, G, T
    senza usare dizionari o la funzione count().
    Restituisce una lista [A, C, G, T].
    """
    count_A = 0
    count_C = 0
    count_G = 0
    count_T = 0

    for gene in dna:
        if gene == 'A':
            count_A += 1
        elif gene == 'C':
            count_C += 1
        elif gene == 'G':
            count_G += 1
        elif gene == 'T':
            count_T += 1

    return [count_A, count_C, count_G, count_T]


def frequency(dna):
    """
    Calcola la frequenza di ciascun gene
    facendo uso della funzione count().
    """
    counts = count(dna)
    total = len(dna)

    frequencies = []
    for c in counts:
        frequencies.append(c / total)

    return frequencies


def exercise2():
    """
    Funzione di collaudo dell'esercizio 2.
    """
    n = int(input("Inserisci la lunghezza della sequenza: "))

    dna = dna_list(n)
    print("Sequenza DNA:", dna)

    c = count(dna)
    print("Conteggi [A, C, G, T]:", c)

    f = frequency(dna)
    print("Frequenze [A, C, G, T]:", f)


exercise2()
