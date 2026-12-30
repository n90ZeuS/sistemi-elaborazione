# Facsimile d'esame n. 3
# Soluzione dell'esercizio 1: Magazzino del negozio online (10 punti)

# ============================================================
# ESERCIZIO 1 — Magazzino del negozio online (classe)
# ============================================================


class Prodotto:
    # 1.1
    def __init__(self, nome: str, prezzo: float, giacenza: int = 0) -> None:
        self.nome: str = nome
        self.prezzo: float = prezzo
        self.giacenza: int = giacenza

    # 1.2
    def __repr__(self) -> str:
        return f"{self.nome}: {self.giacenza} pezzi a {self.prezzo:.2f} euro"

    # 1.3
    def valore_magazzino(self) -> float:
        return self.prezzo * self.giacenza

    # 1.4
    def vendi(self, quantita: int) -> bool:
        if quantita <= 0 or quantita > self.giacenza:
            return False
        self.giacenza -= quantita
        return True

    def rifornisci(self, quantita: int) -> bool:
        if quantita <= 0:
            return False
        self.giacenza += quantita
        return True


# 1.5
def crea_prodotti(nomi: list[str], prezzi: list[float], giacenza: int) -> list[Prodotto]:
    prodotti: list[Prodotto] = []
    for i in range(len(nomi)):
        prodotti.append(Prodotto(nomi[i], prezzi[i], giacenza))
    return prodotti


# 1.6
def rifornisci_sotto_scorta(prodotti: list[Prodotto], soglia: int, quantita: int) -> int:
    riforniti: int = 0
    for prodotto in prodotti:
        if prodotto.giacenza < soglia:
            prodotto.rifornisci(quantita)
            riforniti += 1
    return riforniti


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio1.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    prodotti = [
        Prodotto("Penna", 1.5, 40),
        Prodotto("Quaderno", 3.2, 15),
        Prodotto("Zaino", 25.0, 4),
        Prodotto("Astuccio", 8.0),
        Prodotto("Righello", 0.9, 100),
    ]

    # 1.1
    print(prodotti[0].prezzo)  # 1.5
    print(prodotti[3].giacenza)  # 0

    # 1.2
    print(prodotti[1])  # Quaderno: 15 pezzi a 3.20 euro

    # 1.3
    print(prodotti[2].valore_magazzino())  # 100.0
    print(prodotti[3].valore_magazzino())  # 0.0

    # 1.4
    z = prodotti[2]
    print(z.vendi(3))  # True
    print(z)  # Zaino: 1 pezzi a 25.00 euro
    print(z.vendi(2))  # False
    print(z.vendi(0))  # False
    print(z.giacenza)  # 1
    print(z.rifornisci(9))  # True
    print(z.rifornisci(-5))  # False
    print(z.giacenza)  # 10
    z.vendi(9)

    # 1.5
    nuovi = crea_prodotti(["Penna", "Quaderno", "Zaino"], [1.5, 3.2, 25.0], 10)
    print(nuovi)  # [Penna: 10 pezzi a 1.50 euro, Quaderno: 10 pezzi a 3.20 euro, Zaino: 10 pezzi a 25.00 euro]
    print(crea_prodotti([], [], 5))  # []

    # 1.6
    print(rifornisci_sotto_scorta(nuovi, 15, 5))  # 3
    print(nuovi[0])  # Penna: 15 pezzi a 1.50 euro
    print(rifornisci_sotto_scorta(nuovi, 15, 5))  # 0
    print(rifornisci_sotto_scorta(prodotti, 20, 10))  # 3
    print(prodotti[3].giacenza)  # 10


collaudo()
