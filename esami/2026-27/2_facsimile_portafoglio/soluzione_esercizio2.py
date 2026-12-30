# Facsimile d'esame n. 2
# Soluzione dell'esercizio 2: Operazioni in formato testo (10 punti)

# ============================================================
# ESERCIZIO 2 — Operazioni in formato testo (liste e stringhe)
# ============================================================


# 2.1
def importo_da_testo(testo: str) -> float:
    pulito: str = testo.replace("€", "").replace(" ", "").replace(".", "")
    return float(pulito.replace(",", "."))


# 2.2
def ticker(nome: str) -> str:
    lettere: str = "".join(nome.split())
    return lettere[:3].upper()


# 2.3
def isin_valido(codice: str) -> bool:
    if len(codice) != 12:
        return False
    for i in range(len(codice)):
        c: str = codice[i]
        if i < 2:
            if not (c.isalpha() and c.isupper()):
                return False
        elif not c.isdigit():
            return False
    return True


# 2.4
def elabora_operazioni(righe: list[str]) -> tuple[list[str], int]:
    valide: list[str] = []
    scartate: int = 0
    for riga in righe:
        campi: list[str] = riga.split(";")
        if len(campi) != 3:
            scartate += 1
            continue
        isin: str = campi[0].strip().upper()
        tipo: str = campi[1].strip().lower()
        quantita: str = campi[2].strip()
        if not isin_valido(isin) or not quantita.isdigit() or int(quantita) == 0:
            scartate += 1
        elif tipo == "acquisto":
            valide.append(f"{isin}: +{quantita}")
        elif tipo == "vendita":
            valide.append(f"{isin}: -{quantita}")
        else:
            scartate += 1
    return valide, scartate


# COLLAUDO: non dà punti, serve a provare il file con python3 esercizio2.py
# Accanto a ogni print c'è l'output atteso.
def collaudo() -> None:
    righe = [
        "it0001234567; Acquisto ;100",
        "IT0007654321;vendita;30",
        "FR0000123456;ACQUISTO;abc",
        "us0378331005;scambio;10",
        "DE0005190003;acquisto",
        "IT0001234567;vendita;0",
        " de0005190003 ;Vendita; 25 ",
    ]

    # 2.1
    print(importo_da_testo("€ 1.250,50"))  # 1250.5
    print(importo_da_testo("12,5"))  # 12.5
    print(importo_da_testo("€3.000"))  # 3000.0
    print(importo_da_testo(" 0,99 €"))  # 0.99

    # 2.2
    print(ticker("Banca Intesa"))  # BAN
    print(ticker("Eni"))  # ENI
    print(ticker("a2a"))  # A2A
    print(ticker("Co"))  # CO

    # 2.3
    print(isin_valido("IT0001234567"))  # True
    print(isin_valido("it0001234567"))  # False
    print(isin_valido("IT000123456"))  # False
    print(isin_valido("IT00012345X7"))  # False
    print(isin_valido("1T0001234567"))  # False

    # 2.4
    print(elabora_operazioni(righe))  # (['IT0001234567: +100', 'IT0007654321: -30', 'DE0005190003: -25'], 4)
    print(elabora_operazioni([]))  # ([], 0)


collaudo()
