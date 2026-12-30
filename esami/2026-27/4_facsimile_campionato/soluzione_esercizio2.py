# Facsimile d'esame n. 4
# Soluzione dell'esercizio 2: Date, risultati e codici (10 punti)

# ============================================================
# ESERCIZIO 2 — Date, risultati e codici (liste e stringhe)
# ============================================================


# 2.1
def riformatta_data(data: str) -> str:
    parti: list[str] = data.split("-")
    return "/".join([parti[2], parti[1], parti[0]])


# 2.2
def inverti_risultato(risultato: str) -> str:
    gol: list[str] = risultato.split("-")
    return gol[1] + "-" + gol[0]


# 2.3
def codice_partita_valido(codice: str) -> bool:
    if len(codice) != 8:
        return False
    for i in range(len(codice)):
        c: str = codice[i]
        if i < 2:
            if not (c.isalpha() and c == c.upper()):
                return False
        elif not c.isdigit():
            return False
    giornata: int = int(codice[2:4])
    return 1 <= giornata <= 38


# 2.4
def totale_gol(righe: list[str]) -> tuple[int, int]:
    partite: int = 0
    gol_totali: int = 0
    for riga in righe:
        campi: list[str] = riga.split(";")
        if len(campi) != 3:
            continue
        gol: list[str] = campi[2].strip().split("-")
        if len(gol) == 2 and gol[0].isdigit() and gol[1].isdigit():
            partite += 1
            gol_totali += int(gol[0]) + int(gol[1])
    return partite, gol_totali


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio2.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    righe = [
        "Inter;Milan; 2-1",
        "Roma;Lazio;0-0 ",
        "Torino;Juventus;1-x",
        "Verona;Napoli;1-3",
        "Genoa;Bologna",
    ]

    # 2.1
    print(riformatta_data("2026-03-15"))  # 15/03/2026
    print(riformatta_data("1999-12-01"))  # 01/12/1999

    # 2.2
    print(inverti_risultato("2-1"))  # 1-2
    print(inverti_risultato("10-0"))  # 0-10
    print(inverti_risultato("3-3"))  # 3-3

    # 2.3
    print(codice_partita_valido("SA051234"))  # True
    print(codice_partita_valido("SA381234"))  # True
    print(codice_partita_valido("SA391234"))  # False
    print(codice_partita_valido("SA001234"))  # False
    print(codice_partita_valido("sa051234"))  # False
    print(codice_partita_valido("SA05123"))  # False
    print(codice_partita_valido("SA05X234"))  # False

    # 2.4
    print(totale_gol(righe))  # (3, 7)
    print(totale_gol([]))  # (0, 0)


collaudo()
