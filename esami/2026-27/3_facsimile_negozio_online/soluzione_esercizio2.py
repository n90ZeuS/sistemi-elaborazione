# Facsimile d'esame n. 3
# Soluzione dell'esercizio 2: Spedizioni e codici (10 punti)

# ============================================================
# ESERCIZIO 2 — Spedizioni e codici (liste e stringhe)
# ============================================================


# 2.1
def slug(titolo: str) -> str:
    return "-".join(titolo.lower().split())


# 2.2
def maschera_codice(codice: str) -> str:
    if len(codice) <= 4:
        return codice
    return "*" * (len(codice) - 4) + codice[-4:]


# 2.3
def codice_prodotto_valido(codice: str) -> bool:
    if len(codice) != 6:
        return False
    if not (codice[0].isalpha() and codice[0].isupper()):
        return False
    if not (codice[1].isalpha() and codice[1].isupper()):
        return False
    if not codice[2:].isdigit():
        return False
    somma: int = 0
    for c in codice[2:5]:
        somma += int(c)
    return somma % 10 == int(codice[5])


# 2.4
def riepilogo_spedizioni(righe: list[str]) -> str:
    voci: list[str] = []
    for riga in righe:
        campi: list[str] = riga.split(";")
        if len(campi) != 3:
            continue
        data: str = campi[0].strip()
        codice: str = campi[1].strip()
        quantita: str = campi[2].strip()
        if len(data) == 10 and codice_prodotto_valido(codice) and quantita.isdigit():
            voci.append(f"{data[8:]}/{data[5:7]}/{data[:4]} {codice} x{quantita}")
    return " | ".join(voci)


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio2.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    righe = [
        "2026-12-04;AB1236;3",
        " 2026-12-05 ; zz9990 ;1",
        "2026-12-06;QW4509;12",
        "2026-12-07;ZK0017;x",
        "2026-12-08;MN2226",
        "2026-12-09;MN2226;7",
    ]

    # 2.1
    print(slug("  Penna Blu  XL "))  # penna-blu-xl
    print(slug("Zaino"))  # zaino
    print(slug("   ") == "")  # True

    # 2.2
    print(maschera_codice("1234567890123456"))  # ************3456
    print(maschera_codice("AB1236"))  # **1236
    print(maschera_codice("123"))  # 123

    # 2.3
    print(codice_prodotto_valido("AB1236"))  # True
    print(codice_prodotto_valido("QW4500"))  # False
    print(codice_prodotto_valido("ab1236"))  # False
    print(codice_prodotto_valido("AB12367"))  # False
    print(codice_prodotto_valido("A12369"))  # False
    print(codice_prodotto_valido("MN2226"))  # True

    # 2.4
    print(riepilogo_spedizioni(righe))  # 04/12/2026 AB1236 x3 | 06/12/2026 QW4509 x12 | 09/12/2026 MN2226 x7
    print(riepilogo_spedizioni([]) == "")  # True


collaudo()
