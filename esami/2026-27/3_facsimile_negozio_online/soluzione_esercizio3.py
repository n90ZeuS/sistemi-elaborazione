# Facsimile d'esame n. 3
# Soluzione dell'esercizio 3: Vendite e prezzi (10 punti)

# ============================================================
# ESERCIZIO 3 — Vendite e prezzi (algoritmi)
# ============================================================


# 3.1
def picchi_locali(vendite: list[int]) -> list[int]:
    indici: list[int] = []
    for i in range(1, len(vendite) - 1):
        if vendite[i] > vendite[i - 1] and vendite[i] > vendite[i + 1]:
            indici.append(i)
    return indici


# 3.2
def coppie_stesso_prezzo(prodotti: list[tuple[str, float]]) -> list[tuple[str, str]]:
    coppie: list[tuple[str, str]] = []
    for i in range(len(prodotti)):
        for j in range(i + 1, len(prodotti)):
            if prodotti[i][1] == prodotti[j][1]:
                coppie.append((prodotti[i][0], prodotti[j][0]))
    return coppie


# 3.3
def ordina_per_importo(vendite: list[tuple[str, float]]) -> list[tuple[str, float]]:
    copia: list[tuple[str, float]] = []
    for v in vendite:
        copia.append(v)
    for i in range(len(copia) - 1):
        posmax: int = i
        for j in range(i + 1, len(copia)):
            if copia[j][1] > copia[posmax][1]:
                posmax = j
        temp: tuple[str, float] = copia[i]
        copia[i] = copia[posmax]
        copia[posmax] = temp
    return copia


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio3.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    # 3.1
    print(picchi_locali([3, 8, 5, 5, 9, 2, 6, 4]))  # [1, 4, 6]
    print(picchi_locali([1, 2, 3, 4]))  # []
    print(picchi_locali([4, 4, 4]))  # []
    print(picchi_locali([5, 1]))  # []

    # 3.2
    listino = [("Penna", 1.5), ("Quaderno", 3.2), ("Matita", 1.5),
               ("Gomma", 0.8), ("Evidenziatore", 1.5), ("Colla", 3.2)]
    print(coppie_stesso_prezzo(listino))  # [('Penna', 'Matita'), ('Penna', 'Evidenziatore'), ('Quaderno', 'Colla'), ('Matita', 'Evidenziatore')]
    print(coppie_stesso_prezzo([("Zaino", 25.0), ("Astuccio", 8.0)]))  # []

    # 3.3
    vendite = [("Zaino", 100.0), ("Penna", 60.0), ("Righello", 90.0), ("Quaderno", 48.0)]
    print(ordina_per_importo(vendite))  # [('Zaino', 100.0), ('Righello', 90.0), ('Penna', 60.0), ('Quaderno', 48.0)]
    print(vendite)  # [('Zaino', 100.0), ('Penna', 60.0), ('Righello', 90.0), ('Quaderno', 48.0)]
    print(ordina_per_importo([]))  # []


collaudo()
