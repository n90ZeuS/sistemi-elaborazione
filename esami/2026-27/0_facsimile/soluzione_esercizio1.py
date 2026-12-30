# T14 — Esercitazione: facsimile d'esame
# Soluzione dell'esercizio 1: Corsi della palestra (10 punti)

# ============================================================
# ESERCIZIO 1 — Corsi della palestra (classe)
# Il numero di posti è sempre maggiore di 0.
# ============================================================


class Corso:
    # 1.1
    def __init__(self, nome: str, posti: int, iscritti: int = 0) -> None:
        self.nome: str = nome
        self.posti: int = posti
        self.iscritti: int = iscritti

    # 1.2
    def __repr__(self) -> str:
        return f"{self.nome}: {self.iscritti}/{self.posti} iscritti ({self.iscritti / self.posti:.1%})"

    # 1.3
    def occupazione(self) -> float:
        return self.iscritti / self.posti

    # 1.4
    def stato(self) -> str:
        occ: float = self.occupazione()
        if occ >= 1:
            return "completo"
        elif occ >= 0.7:
            return "quasi pieno"
        elif occ >= 0.3:
            return "attivo"
        else:
            return "a rischio"


# 1.5
def corsi_con_stato(corsi: list[Corso], stato: str) -> list[Corso]:
    risultato: list[Corso] = []
    for corso in corsi:
        if corso.stato() == stato:
            risultato.append(corso)
    return risultato


# 1.6
def corso_piu_pieno(corsi: list[Corso]) -> Corso:
    migliore: Corso = corsi[0]
    for corso in corsi:
        if corso.occupazione() > migliore.occupazione():
            migliore = corso
    return migliore


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio1.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    corsi = [
        Corso("Yoga", 20, 18),
        Corso("Pilates", 15, 15),
        Corso("Spinning", 25, 10),
        Corso("Crossfit", 12, 2),
        Corso("Nuoto", 30, 22),
    ]

    # 1.1
    print(Corso("Yoga", 20, 18).posti)  # 20
    print(Corso("Nuoto", 30).iscritti)  # 0

    # 1.2
    print(Corso("Yoga", 20, 18))  # Yoga: 18/20 iscritti (90.0%)

    # 1.3
    print(corsi[0].occupazione())  # 0.9
    print(corsi[2].occupazione())  # 0.4

    # 1.4
    print([c.stato() for c in corsi])  # ['quasi pieno', 'completo', 'attivo', 'a rischio', 'quasi pieno']

    # 1.5
    print(corsi_con_stato(corsi, "quasi pieno"))  # [Yoga: 18/20 iscritti (90.0%), Nuoto: 22/30 iscritti (73.3%)]
    print(corsi_con_stato(corsi, "chiuso"))  # []

    # 1.6
    print(corso_piu_pieno(corsi))  # Pilates: 15/15 iscritti (100.0%)


collaudo()
