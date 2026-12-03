# T14 — Esercitazione: facsimile d'esame
# Esercizio 3: Ingressi giornalieri (10 punti). Le funzioni restituiscono un valore segnaposto: il file gira anche incompleto.

# ============================================================
# ESERCIZIO 3 — Ingressi giornalieri (10 punti) -> esercizio3.py
# ============================================================


# 3.1 [3 punti]
def serie_piu_lunga(ingressi: list[int], soglia: int) -> int:
    """Lunghezza della serie più lunga di giorni consecutivi con almeno `soglia` ingressi
    (0 se nessun giorno la raggiunge). Non usare max().

    ingressi = [12, 30, 25, 8, 40, 41, 35, 38, 5, 22]
    serie_piu_lunga(ingressi, 20)    -> 4
    serie_piu_lunga(ingressi, 38)    -> 2
    serie_piu_lunga(ingressi, 100)   -> 0
    serie_piu_lunga([1, 9, 9, 9], 5) -> 3
    """
    return 0


# 3.2 [3 punti]
def coppie_giorni(ingressi: list[int], totale: int) -> list[tuple[int, int]]:
    """Coppie di indici (i, j), con i < j, tali che ingressi[i] + ingressi[j] == totale.
    In ordine di i e poi di j, ogni coppia una volta sola. Non usare sum().

    coppie_giorni([10, 25, 15, 30, 5], 40)   -> [(0, 3), (1, 2)]
    coppie_giorni([20, 20, 20], 40)          -> [(0, 1), (0, 2), (1, 2)]
    coppie_giorni([1, 2, 3], 100)            -> []
    """
    return []


# 3.3 [4 punti]
def fondi(a: list[int], b: list[int]) -> list[int]:
    """Fonde due liste già ordinate in una nuova lista ordinata.
    Non usare sort() né sorted().

    fondi([2, 5, 9], [1, 5, 7, 12])   -> [1, 2, 5, 5, 7, 9, 12]
    fondi([], [3, 4])                 -> [3, 4]
    fondi([3, 4], [])                 -> [3, 4]
    """
    return []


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
