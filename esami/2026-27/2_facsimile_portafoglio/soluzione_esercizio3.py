# Facsimile d'esame n. 2
# Soluzione dell'esercizio 3: Prezzi giornalieri (10 punti)

# ============================================================
# ESERCIZIO 3 — Prezzi giornalieri (algoritmi)
# ============================================================


# 3.1
def serie_rialzi(prezzi: list[float]) -> int:
    migliore: int = 0
    corrente: int = 0
    for i in range(1, len(prezzi)):
        if prezzi[i] > prezzi[i - 1]:
            corrente += 1
            if corrente > migliore:
                migliore = corrente
        else:
            corrente = 0
    return migliore


# 3.2
def miglior_affare(prezzi: list[float]) -> tuple[int, int]:
    migliore: tuple[int, int] = (0, 1)
    guadagno_migliore: float = prezzi[1] - prezzi[0]
    for i in range(len(prezzi)):
        for j in range(i + 1, len(prezzi)):
            guadagno: float = prezzi[j] - prezzi[i]
            if guadagno > guadagno_migliore:
                guadagno_migliore = guadagno
                migliore = (i, j)
    return migliore


# 3.3
def ordina_inserzione(numeri: list[float]) -> list[float]:
    nuova: list[float] = []
    for numero in numeri:
        nuova.append(numero)
    for i in range(1, len(nuova)):
        chiave: float = nuova[i]
        j: int = i - 1
        while j >= 0 and nuova[j] > chiave:
            nuova[j + 1] = nuova[j]
            j -= 1
        nuova[j + 1] = chiave
    return nuova


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio3.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    prezzi = [10.0, 12.5, 9.0, 14.0, 13.0, 8.0, 11.5]

    # 3.1
    print(serie_rialzi([10, 11, 12, 11, 12, 13, 14, 13]))  # 3
    print(serie_rialzi([9, 8, 7]))  # 0
    print(serie_rialzi([5, 6, 7, 8]))  # 3
    print(serie_rialzi([4]))  # 0

    # 3.2
    print(miglior_affare(prezzi))  # (2, 3)
    print(miglior_affare([5, 5, 5]))  # (0, 1)
    print(miglior_affare([9, 7, 4]))  # (0, 1)
    print(miglior_affare([3, 8, 1, 6]))  # (0, 1)

    # 3.3
    originale = [30, 10, 20, 10, 5]
    print(ordina_inserzione(originale))  # [5, 10, 10, 20, 30]
    print(originale)  # [30, 10, 20, 10, 5]
    print(ordina_inserzione([7.5, 2.0, 9.25]))  # [2.0, 7.5, 9.25]
    print(ordina_inserzione([]))  # []


collaudo()
