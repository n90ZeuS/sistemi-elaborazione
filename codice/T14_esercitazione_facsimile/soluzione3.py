# T14 — Esercitazione: facsimile d'esame
# Soluzione dell'esercizio 3: Ingressi giornalieri (10 punti)

# ============================================================
# ESERCIZIO 3 — Ingressi giornalieri (algoritmi)
# ============================================================


# 3.1
def serie_piu_lunga(ingressi: list[int], soglia: int) -> int:
    migliore: int = 0
    corrente: int = 0
    for valore in ingressi:
        if valore >= soglia:
            corrente += 1
            if corrente > migliore:
                migliore = corrente
        else:
            corrente = 0
    return migliore


# 3.2
def coppie_giorni(ingressi: list[int], totale: int) -> list[tuple[int, int]]:
    coppie: list[tuple[int, int]] = []
    for i in range(len(ingressi)):
        for j in range(i + 1, len(ingressi)):
            if ingressi[i] + ingressi[j] == totale:
                coppie.append((i, j))
    return coppie


# 3.3
def fondi(a: list[int], b: list[int]) -> list[int]:
    risultato: list[int] = []
    i: int = 0
    j: int = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            risultato.append(a[i])
            i += 1
        else:
            risultato.append(b[j])
            j += 1
    while i < len(a):
        risultato.append(a[i])
        i += 1
    while j < len(b):
        risultato.append(b[j])
        j += 1
    return risultato


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio3.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    ingressi = [12, 30, 25, 8, 40, 41, 35, 38, 5, 22]

    # 3.1
    print(serie_piu_lunga(ingressi, 20))  # 4
    print(serie_piu_lunga(ingressi, 38))  # 2
    print(serie_piu_lunga(ingressi, 100))  # 0
    print(serie_piu_lunga([1, 9, 9, 9], 5))  # 3

    # 3.2
    print(coppie_giorni([10, 25, 15, 30, 5], 40))  # [(0, 3), (1, 2)]
    print(coppie_giorni([20, 20, 20], 40))  # [(0, 1), (0, 2), (1, 2)]
    print(coppie_giorni([1, 2, 3], 100))  # []

    # 3.3
    print(fondi([2, 5, 9], [1, 5, 7, 12]))  # [1, 2, 5, 5, 7, 9, 12]
    print(fondi([], [3, 4]))  # [3, 4]
    print(fondi([3, 4], []))  # [3, 4]


collaudo()
