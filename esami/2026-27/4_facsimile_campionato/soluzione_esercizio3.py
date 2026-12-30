# Facsimile d'esame n. 4
# Soluzione dell'esercizio 3: Andamento della stagione (10 punti)

# ============================================================
# ESERCIZIO 3 — Andamento della stagione (algoritmi)
# ============================================================


# 3.1
def striscia_senza_sconfitte(esiti: list[str]) -> int:
    migliore: int = 0
    corrente: int = 0
    for esito in esiti:
        if esito != "P":
            corrente += 1
            if corrente > migliore:
                migliore = corrente
        else:
            corrente = 0
    return migliore


# 3.2
def posizioni(punti: list[int]) -> list[int]:
    risultato: list[int] = []
    for i in range(len(punti)):
        maggiori: int = 0
        for j in range(len(punti)):
            if punti[j] > punti[i]:
                maggiori += 1
        risultato.append(1 + maggiori)
    return risultato


# 3.3
def ordina_decrescente(numeri: list[int]) -> tuple[list[int], int]:
    lista: list[int] = []
    for n in numeri:
        lista.append(n)
    scambi: int = 0
    for passata in range(len(lista) - 1):
        for i in range(len(lista) - 1 - passata):
            if lista[i] < lista[i + 1]:
                temp: int = lista[i]
                lista[i] = lista[i + 1]
                lista[i + 1] = temp
                scambi += 1
    return lista, scambi


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio3.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    # 3.1
    print(striscia_senza_sconfitte(["V", "N", "V", "P", "V", "V", "N", "V", "P"]))  # 4
    print(striscia_senza_sconfitte(["P", "P", "P"]))  # 0
    print(striscia_senza_sconfitte(["V", "V", "N"]))  # 3
    print(striscia_senza_sconfitte([]))  # 0

    # 3.2
    print(posizioni([15, 12, 12, 7, 20]))  # [2, 3, 3, 5, 1]
    print(posizioni([9, 9, 9]))  # [1, 1, 1]
    print(posizioni([]))  # []

    # 3.3
    originale = [4, 9, 2, 7]
    print(ordina_decrescente(originale))  # ([9, 7, 4, 2], 3)
    print(originale)  # [4, 9, 2, 7]
    print(ordina_decrescente([5, 4, 3]))  # ([5, 4, 3], 0)
    print(ordina_decrescente([1, 2, 3]))  # ([3, 2, 1], 3)
    print(ordina_decrescente([]))  # ([], 0)


collaudo()
