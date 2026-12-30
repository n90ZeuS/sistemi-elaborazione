# Facsimile d'esame n. 2
# Soluzione dell'esercizio 1: Titoli in portafoglio (10 punti)

# ============================================================
# ESERCIZIO 1 — Titoli in portafoglio (classe)
# Il prezzo è sempre maggiore di 0.
# ============================================================


class Titolo:
    # 1.1
    def __init__(self, nome: str, prezzo: float, quantita: int = 0) -> None:
        self.nome: str = nome
        self.prezzo: float = prezzo
        self.quantita: int = quantita

    # 1.2
    def __repr__(self) -> str:
        return f"{self.nome}: {self.quantita} azioni a {self.prezzo:.2f} euro (valore {self.valore():.2f})"

    # 1.3
    def valore(self) -> float:
        return self.prezzo * self.quantita

    # 1.4
    def vendi(self, n: int) -> bool:
        if n <= 0 or n > self.quantita:
            return False
        self.quantita -= n
        return True


# 1.5
def valore_totale(titoli: list[Titolo]) -> float:
    totale: float = 0.0
    for titolo in titoli:
        totale += titolo.valore()
    return totale


# 1.6
def vendi_da_tutti(titoli: list[Titolo], n: int) -> list[Titolo]:
    venduti: list[Titolo] = []
    for titolo in titoli:
        if titolo.vendi(n):
            venduti.append(titolo)
    return venduti


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio1.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    titoli = [
        Titolo("ENEL", 6.5, 100),
        Titolo("ENI", 14.0, 50),
        Titolo("TIM", 0.25, 2000),
        Titolo("Generali", 22.5, 20),
    ]

    # 1.1
    print(Titolo("ENEL", 6.5, 100).quantita)  # 100
    print(Titolo("Pirelli", 5.0).quantita)  # 0

    # 1.2
    print(titoli[0])  # ENEL: 100 azioni a 6.50 euro (valore 650.00)

    # 1.3
    print(titoli[2].valore())  # 500.0
    print(Titolo("Pirelli", 5.0).valore())  # 0.0

    # 1.4
    t = Titolo("ENEL", 6.5, 100)
    print(t.vendi(30))  # True
    print(t)  # ENEL: 70 azioni a 6.50 euro (valore 455.00)
    print(t.vendi(80))  # False
    print(t.vendi(0))  # False
    print(t.quantita)  # 70

    # 1.5
    print(valore_totale(titoli))  # 2300.0
    print(valore_totale([]))  # 0.0

    # 1.6
    print(vendi_da_tutti(titoli, 60))  # [ENEL: 40 azioni a 6.50 euro (valore 260.00), TIM: 1940 azioni a 0.25 euro (valore 485.00)]
    print(valore_totale(titoli))  # 1895.0
    print(vendi_da_tutti(titoli, 5000))  # []


collaudo()
