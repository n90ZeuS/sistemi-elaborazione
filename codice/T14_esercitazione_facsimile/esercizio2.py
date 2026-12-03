# T14 — Esercitazione: facsimile d'esame
# Esercizio 2: Iscrizioni in formato testo (10 punti). Le funzioni restituiscono un valore segnaposto: il file gira anche incompleto.

# ============================================================
# ESERCIZIO 2 — Iscrizioni in formato testo (10 punti) -> esercizio2.py
# ============================================================


# 2.1 [2 punti]
def normalizza_nome(nome: str) -> str:
    """Toglie gli spazi inutili e scrive ogni parola con l'iniziale maiuscola.

    normalizza_nome("  mario ROSSI ")            -> 'Mario Rossi'
    normalizza_nome("anna   maria  de LUCA")     -> 'Anna Maria De Luca'
    """
    return ""


# 2.2 [2 punti]
def sigla(nome: str) -> str:
    """Iniziali maiuscole di tutte le parole del nome.

    sigla("Mario Rossi")           -> 'MR'
    sigla("Anna Maria De Luca")    -> 'AMDL'
    """
    return ""


# 2.3 [3 punti]
def codice_valido(codice: str) -> bool:
    """True se il codice ha la forma PAL-AAAA-NNNN (13 caratteri: PAL maiuscole,
    trattino, 4 cifre, trattino, 4 cifre).

    codice_valido("PAL-2026-0042")   -> True
    codice_valido("PAL-26-0042")     -> False
    codice_valido("pal-2026-0042")   -> False
    codice_valido("PAL-2026-00A2")   -> False
    codice_valido("PAL-2026-042")    -> False
    """
    return False


# 2.4 [3 punti]
def elabora_iscrizioni(righe: list[str]) -> tuple[list[str], int]:
    """Righe 'nome;codice;corso'. Scarta quelle senza 3 campi o con codice non valido.
    Per le altre costruisce 'SIGLA: Nome Normalizzato (corso)' (corso minuscolo, senza spazi).
    Restituisce (lista delle stringhe, numero di righe scartate).

    righe = ["  mario ROSSI ;PAL-2026-0042;yoga", "giulia bianchi;PAL-2025-0107; NUOTO ",
             "luca verdi;PAL-2026-12;spinning", "anna maria de luca;PAL-2024-0003;Pilates",
             "paolo neri;PAL-2026-0150"]
    elabora_iscrizioni(righe)
        -> (['MR: Mario Rossi (yoga)', 'GB: Giulia Bianchi (nuoto)', 'AMDL: Anna Maria De Luca (pilates)'], 2)
    elabora_iscrizioni([])   -> ([], 0)
    """
    return [], 0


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
