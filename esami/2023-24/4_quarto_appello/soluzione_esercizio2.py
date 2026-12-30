# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 16/07/2024 - Esercizio 2

import random


def classify_sequence(sequence, gene):
    """
    Classifica il livello di espressione di un gene
    contando quante volte compare come sottosequenza.
    NON usa la funzione count().
    """
    count = 0
    n = len(sequence)
    m = len(gene)

    # Scorro la sequenza principale
    for i in range(n - m + 1):
        found = True

        # Confronto elemento per elemento
        for j in range(m):
            if sequence[i + j] != gene[j]:
                found = False
                break

        if found:
            count += 1

    if count == 0:
        return "Gene non trovato"
    elif count < 5:
        return "Gene debolmente espresso"
    elif count < 10:
        return "Gene moderatamente espresso"
    else:
        return "Gene fortemente espresso"


def exercise2():
    """
    Funzione di collaudo dell'esercizio 2.
    """
    bases = ['A', 'C', 'G', 'T']

    sequence = []
    for _ in range(1000):
        sequence.append(random.choice(bases))

    gene = []
    for _ in range(3):
        gene.append(random.choice(bases))

    print("Sequenza gene:", gene)

    result = classify_sequence(sequence, gene)
    print("Risultato:", result)



exercise2()
