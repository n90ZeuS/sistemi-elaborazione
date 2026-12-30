# Sistemi di Elaborazione 1 - Facsimile d'esame n. 6
# Soluzione dell'esercizio 1: Serie in streaming (10 punti)

# ============================================================
# ESERCIZIO 1 - Serie in streaming (classe)
# ============================================================


class Serie:
    # 1.1
    def __init__(self, titolo: str, episodi: int, durata: int, visti: int = 0) -> None:
        self.titolo: str = titolo
        self.episodi: int = episodi
        self.durata: int = durata
        self.visti: int = visti

    # 1.2
    def __repr__(self) -> str:
        return f"{self.titolo}: visti {self.visti} su {self.episodi}, restano {self.minuti_rimasti()} min"

    # 1.3
    def minuti_rimasti(self) -> int:
        return (self.episodi - self.visti) * self.durata

    # 1.4
    def guarda_episodio(self) -> bool:
        if self.visti >= self.episodi:
            return False
        self.visti += 1
        return True


# 1.5
def guarda_tutte(serie: list[Serie]) -> list[Serie]:
    finite: list[Serie] = []
    for s in serie:
        if not s.guarda_episodio():
            finite.append(s)
    return finite


# 1.6
def serie_meno_minuti(serie: list[Serie]) -> Serie:
    # c'è almeno una serie con episodi ancora da vedere
    i: int = 0
    while serie[i].minuti_rimasti() == 0:
        i += 1
    migliore: Serie = serie[i]
    for s in serie:
        if s.minuti_rimasti() > 0 and s.minuti_rimasti() < migliore.minuti_rimasti():
            migliore = s
    return migliore


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio1.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    # 1.1
    s = Serie("Dark", 10, 50, 3)
    print(s.episodi)  # 10
    print(Serie("Atlante", 12, 45).visti)  # 0

    # 1.2
    print(s)  # Dark: visti 3 su 10, restano 350 min

    # 1.3
    print(s.minuti_rimasti())  # 350
    print(Serie("Mare", 8, 40, 8).minuti_rimasti())  # 0

    # 1.4
    print(s.guarda_episodio())  # True
    print(s)  # Dark: visti 4 su 10, restano 300 min
    f = Serie("Mare", 8, 40, 8)
    print(f.guarda_episodio())  # False
    print(f)  # Mare: visti 8 su 8, restano 0 min

    # 1.5
    catalogo = [Serie("Dark", 10, 30, 3), Serie("Mare", 8, 30, 8),
                Serie("Atlante", 12, 30), Serie("Cucina", 6, 30, 6)]
    print(guarda_tutte(catalogo))  # [Mare: visti 8 su 8, restano 0 min, Cucina: visti 6 su 6, restano 0 min]
    print(catalogo[0])  # Dark: visti 4 su 10, restano 180 min
    print(catalogo[2])  # Atlante: visti 1 su 12, restano 330 min
    print(guarda_tutte([]))  # []

    # 1.6
    print(serie_meno_minuti(catalogo))  # Dark: visti 4 su 10, restano 180 min


collaudo()
