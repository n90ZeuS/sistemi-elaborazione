# Sistemi di Elaborazione 1 - Facsimile d'esame n. 6
# Soluzione dell'esercizio 3: Tempo di visione (10 punti)

# ============================================================
# ESERCIZIO 3 - Tempo di visione (algoritmi)
# ============================================================


# 3.1
def finestra_migliore(minuti: list[int], k: int) -> int:
    # k è tra 1 e len(minuti)
    miglior_somma: int = 0
    for i in range(k):
        miglior_somma += minuti[i]
    miglior_inizio: int = 0
    for inizio in range(1, len(minuti) - k + 1):
        somma: int = 0
        for i in range(inizio, inizio + k):
            somma += minuti[i]
        if somma > miglior_somma:
            miglior_somma = somma
            miglior_inizio = inizio
    return miglior_inizio


# 3.2
def coppie_film(durate: list[int], limite: int) -> list[tuple[int, int]]:
    coppie: list[tuple[int, int]] = []
    for i in range(len(durate)):
        for j in range(i + 1, len(durate)):
            if durate[i] + durate[j] <= limite:
                coppie.append((i, j))
    return coppie


# 3.3
def primi_maggiori(valori: list[int], k: int) -> list[int]:
    # k è tra 0 e len(valori)
    copia: list[int] = valori[:]
    for passata in range(k):
        posizione_max: int = passata
        for i in range(passata + 1, len(copia)):
            if copia[i] > copia[posizione_max]:
                posizione_max = i
        temp: int = copia[passata]
        copia[passata] = copia[posizione_max]
        copia[posizione_max] = temp
    return copia[:k]


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio3.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    minuti = [30, 45, 0, 60, 90, 20, 10, 75, 80, 15]

    # 3.1
    print(finestra_migliore(minuti, 3))  # 3
    print(finestra_migliore(minuti, 1))  # 4
    print(finestra_migliore(minuti, 10))  # 0
    print(finestra_migliore([5, 5, 5], 2))  # 0

    # 3.2
    print(coppie_film([120, 95, 150, 80, 110], 200))  # [(0, 3), (1, 3), (3, 4)]
    print(coppie_film([100, 100, 100], 200))  # [(0, 1), (0, 2), (1, 2)]
    print(coppie_film([150, 160], 200))  # []

    # 3.3
    print(primi_maggiori([30, 45, 0, 60, 90, 20], 3))  # [90, 60, 45]
    v = [4, 9, 1, 7]
    print(primi_maggiori(v, 2))  # [9, 7]
    print(v)  # [4, 9, 1, 7]
    print(primi_maggiori(v, 4))  # [9, 7, 4, 1]
    print(primi_maggiori(v, 0))  # []


collaudo()
