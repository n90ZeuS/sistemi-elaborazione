# Cognome Nome
# Sistemi di Elaborazione 1

import random

def generate_dna(n):
    """
    Genera una lista di n geni casuali tra A, C, G, T.
    """
    dna = []
    genes = ['A', 'C', 'G', 'T']

    for _ in range(n):
        dna.append(random.choice(genes))

    return dna


def count_occurrences(dna_list):
    """
    Conta le occorrenze di A, C, G, T (in quest'ordine).
    """
    count_A = 0
    count_C = 0
    count_G = 0
    count_T = 0

    for gene in dna_list:
        if gene == 'A':
            count_A += 1
        elif gene == 'C':
            count_C += 1
        elif gene == 'G':
            count_G += 1
        elif gene == 'T':
            count_T += 1

    return [count_A, count_C, count_G, count_T]


def mode_dna(dna_list):
    """
    Calcola la moda della sequenza di DNA.
    """
    counts = count_occurrences(dna_list)
    genes = ['A', 'C', 'G', 'T']
    mode_list = []
    max_count = 0
    for i in range(4):
        count = counts[i]
        gene = genes[i]
        if count > max_count:
            max_count = count
            mode_list = [gene]
        elif count == max_count:
            mode_list.append(gene)
    
    return mode_list


def exercise2():
    """
    Funzione di collaudo.
    """
    n = int(input("Inserisci la lunghezza della sequenza DNA: "))
    dna = generate_dna(n)

    print("\nSequenza DNA:")
    print(dna)

    print("\nOccorrenze [A, C, G, T]:")
    print(count_occurrences(dna))

    print("\nModa della sequenza:")
    print(mode_dna(dna))


exercise2()
