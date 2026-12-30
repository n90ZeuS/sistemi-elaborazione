# Sistemi di Elaborazione 1 - Facsimile d'esame n. 6
# Soluzione dell'esercizio 2: Registro delle visioni (10 punti)

# ============================================================
# ESERCIZIO 2 - Registro delle visioni (liste e stringhe)
# ============================================================


# 2.1
def durata_testo(minuti: int) -> str:
    ore: int = minuti // 60
    resto: int = minuti % 60
    if resto < 10:
        return str(ore) + "h0" + str(resto)
    return str(ore) + "h" + str(resto)


# 2.2
def titolo_breve(titolo: str, n: int) -> str:
    if len(titolo) > n:
        return titolo[:n] + "..."
    return titolo


# 2.3
def codice_valido(codice: str) -> bool:
    if len(codice) != 8:
        return False
    for i in range(len(codice)):
        if i % 2 == 0:
            if not (codice[i].isalpha() and codice[i].isupper()):
                return False
        else:
            if not codice[i].isdigit():
                return False
    return True


# 2.4
def visioni_utente(righe: list[str], utente: str) -> tuple[list[str], int]:
    elenco: list[str] = []
    totale: int = 0
    for riga in righe:
        campi: list[str] = riga.split(";")
        if len(campi) == 3 and campi[0].strip().lower() == utente.lower():
            minuti: str = campi[2].strip()
            if minuti.isdigit():
                elenco.append(f"{campi[1].strip()}: {minuti} min")
                totale += int(minuti)
    return elenco, totale


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio2.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    righe = [
        " Marco ;2026-03-07;45",
        "giulia;2026-03-07;120",
        "MARCO;2026-03-09; 30 ",
        "marco;2026-03-10;abc",
        "marco;2026-03-11",
        "marco;2026-04-01;60",
    ]

    # 2.1
    print(durata_testo(135))  # 2h15
    print(durata_testo(45))  # 0h45
    print(durata_testo(120))  # 2h00
    print(durata_testo(61))  # 1h01

    # 2.2
    print(titolo_breve("Il Trono di Spade", 8))  # Il Trono...
    print(titolo_breve("Dark", 8))  # Dark
    print(titolo_breve("Dark", 4))  # Dark

    # 2.3
    print(codice_valido("A1B2C3D4"))  # True
    print(codice_valido("a1B2C3D4"))  # False
    print(codice_valido("AB12C3D4"))  # False
    print(codice_valido("A1B2C3D"))  # False
    print(codice_valido("A1B2C3D45"))  # False

    # 2.4
    print(visioni_utente(righe, "marco"))  # (['2026-03-07: 45 min', '2026-03-09: 30 min', '2026-04-01: 60 min'], 135)
    print(visioni_utente(righe, "luca"))  # ([], 0)


collaudo()
