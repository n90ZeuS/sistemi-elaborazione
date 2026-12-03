# T14 — Esercitazione: facsimile d'esame
# Soluzione dell'esercizio 2: Iscrizioni in formato testo (10 punti)

# ============================================================
# ESERCIZIO 2 — Iscrizioni in formato testo (liste e stringhe)
# ============================================================


# 2.1
def normalizza_nome(nome: str) -> str:
    parole: list[str] = nome.split()
    risultato: list[str] = []
    for parola in parole:
        risultato.append(parola.capitalize())
    return " ".join(risultato)


# 2.2
def sigla(nome: str) -> str:
    iniziali: str = ""
    for parola in nome.split():
        iniziali += parola[0].upper()
    return iniziali


# 2.3
def codice_valido(codice: str) -> bool:
    if len(codice) != 13:
        return False
    if codice[:4] != "PAL-":
        return False
    if not codice[4:8].isdigit():
        return False
    if codice[8] != "-":
        return False
    return codice[9:].isdigit()


# 2.4
def elabora_iscrizioni(righe: list[str]) -> tuple[list[str], int]:
    valide: list[str] = []
    scartate: int = 0
    for riga in righe:
        campi: list[str] = riga.split(";")
        if len(campi) == 3 and codice_valido(campi[1].strip()):
            nome: str = normalizza_nome(campi[0])
            corso: str = campi[2].strip().lower()
            valide.append(f"{sigla(nome)}: {nome} ({corso})")
        else:
            scartate += 1
    return valide, scartate


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio2.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    righe = [
        "  mario ROSSI ;PAL-2026-0042;yoga",
        "giulia bianchi;PAL-2025-0107; NUOTO ",
        "luca verdi;PAL-2026-12;spinning",
        "anna maria de luca;PAL-2024-0003;Pilates",
        "paolo neri;PAL-2026-0150",
    ]

    # 2.1
    print(normalizza_nome("  mario ROSSI "))  # Mario Rossi
    print(normalizza_nome("anna   maria  de LUCA"))  # Anna Maria De Luca

    # 2.2
    print(sigla("Mario Rossi"))  # MR
    print(sigla("Anna Maria De Luca"))  # AMDL

    # 2.3
    print(codice_valido("PAL-2026-0042"))  # True
    print(codice_valido("PAL-26-0042"))  # False
    print(codice_valido("pal-2026-0042"))  # False
    print(codice_valido("PAL-2026-00A2"))  # False
    print(codice_valido("PAL-2026-042"))  # False

    # 2.4
    print(elabora_iscrizioni(righe))  # (['MR: Mario Rossi (yoga)', 'GB: Giulia Bianchi (nuoto)', 'AMDL: Anna Maria De Luca (pilates)'], 2)
    print(elabora_iscrizioni([]))  # ([], 0)


collaudo()
