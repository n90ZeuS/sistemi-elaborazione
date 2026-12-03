# T14 — Esercitazione: facsimile d'esame
# Esercizio 1: Corsi della palestra (10 punti). Le funzioni restituiscono un valore segnaposto: il file gira anche incompleto.

# ============================================================
# ESERCIZIO 1 — Corsi della palestra (10 punti) -> esercizio1.py
# ============================================================
# Ogni corso ha un nome, un numero di posti e un numero di iscritti.
# Il numero di posti è sempre maggiore di 0.


class Corso:
    # 1.1 [2 punti]
    def __init__(self, nome: str, posti: int, iscritti: int = 0) -> None:
        """Salva nome, posti e iscritti (default 0) negli attributi con lo stesso nome.

        Corso("Yoga", 20, 18).posti   -> 20
        Corso("Nuoto", 30).iscritti   -> 0
        """
        self.nome: str = ""
        self.posti: int = 1  # segnaposto: da sistemare
        self.iscritti: int = 0

    # 1.2 [1 punto]
    def __repr__(self) -> str:
        """Formato 'Yoga: 18/20 iscritti (90.0%)', percentuale con una cifra decimale."""
        return ""

    # 1.3 [1 punto]
    def occupazione(self) -> float:
        """Iscritti diviso posti.

        Corso("Yoga", 20, 18).occupazione()   -> 0.9
        """
        return 0.0

    # 1.4 [2 punti]
    def stato(self) -> str:
        """'completo' se occupazione >= 1, 'quasi pieno' se >= 0.7,
        'attivo' se >= 0.3, 'a rischio' altrimenti.
        """
        return ""


# 1.5 [2 punti]
def corsi_con_stato(corsi: list[Corso], stato: str) -> list[Corso]:
    """Corsi con lo stato richiesto, nello stesso ordine della lista.

    corsi_con_stato(corsi, "quasi pieno")   -> [Yoga: 18/20 iscritti (90.0%), Nuoto: 22/30 iscritti (73.3%)]
    corsi_con_stato(corsi, "chiuso")        -> []
    """
    return []


# 1.6 [2 punti]
def corso_piu_pieno(corsi: list[Corso]) -> Corso:
    """Corso con occupazione più alta (a parità, il primo). La lista ha almeno un corso.
    Non usare max().

    corso_piu_pieno(corsi)   -> Pilates: 15/15 iscritti (100.0%)
    """
    return corsi[0]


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
