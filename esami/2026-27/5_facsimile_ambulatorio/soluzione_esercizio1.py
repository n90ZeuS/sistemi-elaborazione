# Facsimile d'esame n. 5
# Soluzione dell'esercizio 1: Pazienti e indice di massa corporea (10 punti)

# ============================================================
# ESERCIZIO 1 — Pazienti e BMI (classe)
# Peso e altezza sono sempre maggiori di 0.
# ============================================================


class Paziente:
    # 1.1
    def __init__(self, nome: str, eta: int, peso: float, altezza: float = 1.70) -> None:
        self.nome: str = nome
        self.eta: int = eta
        self.peso: float = peso
        self.altezza: float = altezza

    # 1.2
    def __repr__(self) -> str:
        return f"{self.nome}, {self.eta} anni, {self.peso:.2f} kg, {self.altezza:.2f} m"

    # 1.3
    def bmi(self) -> float:
        return self.peso / (self.altezza * self.altezza)

    # 1.4
    def categoria(self) -> str:
        valore: float = self.bmi()
        if valore < 18.5:
            return "sottopeso"
        elif valore < 25:
            return "normopeso"
        elif valore < 30:
            return "sovrappeso"
        else:
            return "obesita"

    def aggiorna_peso(self, nuovo: float) -> bool:
        if nuovo <= 0:
            return False
        self.peso = nuovo
        return True


# 1.5
def crea_pazienti(dati: list[tuple[str, int, float, float]]) -> list[Paziente]:
    pazienti: list[Paziente] = []
    for nome, eta, peso, altezza in dati:
        pazienti.append(Paziente(nome, eta, peso, altezza))
    return pazienti


# 1.6
def conta_categoria(pazienti: list[Paziente], categoria: str) -> int:
    conteggio: int = 0
    for p in pazienti:
        if p.categoria() == categoria:
            conteggio += 1
    return conteggio


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio1.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    dati = [
        ("Anna Rossi", 34, 62.0, 1.68),
        ("Luca Bianchi", 45, 95.5, 1.75),
        ("Sara Neri", 29, 51.0, 1.70),
        ("Marco Gallo", 61, 82.0, 1.80),
        ("Elena Verdi", 52, 70.0, 1.60),
    ]
    pazienti = crea_pazienti(dati)

    # 1.1
    print(Paziente("Anna Rossi", 34, 62.0, 1.68).eta)  # 34
    print(Paziente("Mario Bruni", 40, 80.0).altezza)  # 1.7

    # 1.2
    print(Paziente("Anna Rossi", 34, 62.0, 1.68))  # Anna Rossi, 34 anni, 62.00 kg, 1.68 m

    # 1.3
    print(f"{pazienti[0].bmi():.2f}")  # 21.97
    print(f"{pazienti[1].bmi():.2f}")  # 31.18

    # 1.4
    print([p.categoria() for p in pazienti])  # ['normopeso', 'obesita', 'sottopeso', 'sovrappeso', 'sovrappeso']
    p = Paziente("Anna Rossi", 34, 62.0, 1.68)
    print(p.aggiorna_peso(70.5))  # True
    print(p)  # Anna Rossi, 34 anni, 70.50 kg, 1.68 m
    print(p.aggiorna_peso(0))  # False
    print(p.peso)  # 70.5

    # 1.5
    print(len(pazienti))  # 5
    print(pazienti[3])  # Marco Gallo, 61 anni, 82.00 kg, 1.80 m
    print(crea_pazienti([]))  # []

    # 1.6
    print(conta_categoria(pazienti, "sovrappeso"))  # 2
    print(conta_categoria(pazienti, "obesita"))  # 1
    print(conta_categoria(pazienti, "normopeso"))  # 1
    print(conta_categoria([], "normopeso"))  # 0


collaudo()
