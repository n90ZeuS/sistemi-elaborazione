# Facsimile d'esame n. 4
# Soluzione dell'esercizio 1: Campionato di calcio (10 punti)

# ============================================================
# ESERCIZIO 1 — Campionato di calcio (classe)
# ============================================================


class Squadra:
    # 1.1
    def __init__(self, nome: str, punti: int = 0, gol_fatti: int = 0, gol_subiti: int = 0) -> None:
        self.nome: str = nome
        self.punti: int = punti
        self.gol_fatti: int = gol_fatti
        self.gol_subiti: int = gol_subiti

    # 1.2
    def __repr__(self) -> str:
        return f"{self.nome}: {self.punti} punti (GF {self.gol_fatti}, GS {self.gol_subiti})"

    # 1.3
    def differenza_reti(self) -> int:
        return self.gol_fatti - self.gol_subiti

    # 1.4
    def registra_partita(self, gf: int, gs: int) -> bool:
        if gf < 0 or gs < 0:
            return False
        self.gol_fatti += gf
        self.gol_subiti += gs
        if gf > gs:
            self.punti += 3
        elif gf == gs:
            self.punti += 1
        return True


# 1.5
def totale_punti(squadre: list[Squadra]) -> int:
    totale: int = 0
    for squadra in squadre:
        totale += squadra.punti
    return totale


# 1.6
def miglior_difesa(squadre: list[Squadra]) -> Squadra:
    migliore: Squadra = squadre[0]
    for squadra in squadre:
        if squadra.gol_subiti < migliore.gol_subiti:
            migliore = squadra
    return migliore


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio1.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    squadre = [
        Squadra("Milan", 12, 10, 5),
        Squadra("Inter", 15, 14, 6),
        Squadra("Roma", 7, 6, 9),
        Squadra("Lazio", 4, 3, 8),
        Squadra("Torino", 9, 10, 7),
    ]

    # 1.1
    print(Squadra("Milan", 12, 10, 5).punti)  # 12
    s = Squadra("Genoa")
    print(s.punti, s.gol_fatti, s.gol_subiti)  # 0 0 0

    # 1.2
    print(squadre[0])  # Milan: 12 punti (GF 10, GS 5)

    # 1.3
    print(squadre[0].differenza_reti())  # 5
    print(squadre[3].differenza_reti())  # -5

    # 1.4
    t = Squadra("Milan", 12, 10, 5)
    print(t.registra_partita(2, 1))  # True
    print(t)  # Milan: 15 punti (GF 12, GS 6)
    print(t.registra_partita(0, 0))  # True
    print(t)  # Milan: 16 punti (GF 12, GS 6)
    print(t.registra_partita(0, 3))  # True
    print(t)  # Milan: 16 punti (GF 12, GS 9)
    print(t.registra_partita(-1, 2))  # False
    print(t)  # Milan: 16 punti (GF 12, GS 9)

    # 1.5
    print(totale_punti(squadre))  # 47
    print(totale_punti([squadre[0], squadre[2], squadre[4]]))  # 28
    print(totale_punti([]))  # 0

    # 1.6
    print(miglior_difesa(squadre))  # Milan: 12 punti (GF 10, GS 5)
    print(miglior_difesa(squadre[2:]))  # Torino: 9 punti (GF 10, GS 7)


collaudo()
