# Facsimile d'esame n. 5
# Soluzione dell'esercizio 2: Dati e codici dei pazienti (10 punti)

# ============================================================
# ESERCIZIO 2 — Dati e codici dei pazienti (liste e stringhe)
# ============================================================


# 2.1
def nome_esteso(campo: str) -> str:
    parti: list[str] = campo.split(",")
    parole: list[str] = parti[1].split() + parti[0].split()
    risultato: list[str] = []
    for parola in parole:
        risultato.append(parola.capitalize())
    return " ".join(risultato)


# 2.2
def maschera_codice(codice: str) -> str:
    if len(codice) <= 6:
        return "*" * len(codice)
    return codice[:3] + "*" * (len(codice) - 6) + codice[-3:]


# 2.3
def codice_valido(codice: str) -> bool:
    if len(codice) != 9:
        return False
    if codice[:3] != "VIS":
        return False
    if not codice[3:8].isdigit():
        return False
    return codice[8] == "C" or codice[8] == "O" or codice[8] == "P"


# 2.4
def prestazioni_reparto(righe: list[str], reparto: str) -> list[tuple[str, int]]:
    risultato: list[tuple[str, int]] = []
    for riga in righe:
        campi: list[str] = riga.split(";")
        if len(campi) == 3 and campi[1].strip().lower() == reparto.lower():
            importo: str = campi[2].strip()
            if importo.isdigit():
                risultato.append((campi[0].strip(), int(importo)))
    return risultato


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio2.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    righe = [
        "Anna Rossi; Cardiologia ;120",
        "Luca Bianchi;Ortopedia;80",
        "Sara Neri;CARDIOLOGIA;45",
        "Marco Gallo;Cardiologia;abc",
        "Elena Verdi;Cardiologia",
        "Paolo Conti;cardiologia; 60 ",
    ]

    # 2.1
    print(nome_esteso("ROSSI, anna maria"))  # Anna Maria Rossi
    print(nome_esteso("  de LUCA ,  paolo "))  # Paolo De Luca

    # 2.2
    print(maschera_codice("RSSMRA80A01"))  # RSS*****A01
    print(maschera_codice("ABC123D"))  # ABC*23D
    print(maschera_codice("AB1234"))  # ******

    # 2.3
    print(codice_valido("VIS04215C"))  # True
    print(codice_valido("VIS00873P"))  # True
    print(codice_valido("VIS4215C"))  # False
    print(codice_valido("vis04215C"))  # False
    print(codice_valido("VIS04A15C"))  # False
    print(codice_valido("VIS04215X"))  # False
    print(codice_valido("VIS04215c"))  # False

    # 2.4
    print(prestazioni_reparto(righe, "cardiologia"))  # [('Anna Rossi', 120), ('Sara Neri', 45), ('Paolo Conti', 60)]
    print(prestazioni_reparto(righe, "Ortopedia"))  # [('Luca Bianchi', 80)]
    print(prestazioni_reparto(righe, "Pediatria"))  # []


collaudo()
