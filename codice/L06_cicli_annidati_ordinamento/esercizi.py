# L06 — Cicli annidati e ordinamento
# Soluzioni degli esercizi del laboratorio 06
# (riscaldamento, quattro esercizi, challenge a scelta ed esercizi extra)
#
# Ogni esercizio corrisponde a un file della traccia (nome tra parentesi).
# Per provarne uno solo, copiatelo in un file a parte.
# Tutti i programmi stampano risultati fissi: non serve input().


# ============================================================================
# RISCALDAMENTO: quindici passi su cicli annidati, tabelle e scambi — riscaldamento.py
# ============================================================================
print("--- Riscaldamento ---")

# Passo 1 — Tutte le coppie di due liste
studenti: list[str] = ["Anna", "Marco", "Giulia"]
turni: list[str] = ["mattina", "pomeriggio"]
for studente in studenti:          # ciclo esterno
    for turno in turni:            # ciclo interno
        print(f"{studente} - {turno}")

# Passo 2 — Quante volte gira il corpo
studenti: list[str] = ["Anna", "Marco", "Giulia"]
turni: list[str] = ["mattina", "pomeriggio"]
volte: int = 0
for studente in studenti:
    for turno in turni:
        volte += 1                 # il corpo gira una volta per ogni coppia
print(f"Il corpo gira {volte} volte")
print(f"{len(studenti)} * {len(turni)} = {len(studenti) * len(turni)}")

# Passo 3 — Una lista con sé stessa
tempi: list[float] = [12.5, 30.0, 14.0]
for a in tempi:
    for b in tempi:
        print(f"{a} e {b}: differenza {abs(a - b):.2f}")

# Passo 4 — Coppie senza ripetizioni
tempi: list[float] = [12.5, 30.0, 14.0]
n: int = len(tempi)
for i in range(n):
    for j in range(i + 1, n):      # j parte da i + 1
        print(f"{tempi[i]} e {tempi[j]}: differenza {abs(tempi[i] - tempi[j]):.2f}")

# Passo 5 — Contare le coppie
n: int = 6
coppie: int = 0
for i in range(n):
    for j in range(i + 1, n):
        coppie += 1
print(f"{coppie} coppie, formula {n * (n - 1) // 2}")

# Passo 6 — La coppia più vicina
tempi: list[float] = [35.0, 12.0, 50.0, 20.0, 41.0]
migliore: float = abs(tempi[0] - tempi[1])   # prima coppia
coppia: tuple[float, float] = (tempi[0], tempi[1])
for i in range(len(tempi)):
    for j in range(i + 1, len(tempi)):
        differenza: float = abs(tempi[i] - tempi[j])
        if differenza < migliore:    # trovata una coppia più vicina
            migliore = differenza
            coppia = (tempi[i], tempi[j])
print(f"Coppia più vicina: {coppia}, differenza {migliore:.2f}")

# Passo 7 — Una tabella è una lista di liste
voti: list[list[int]] = [[26, 28, 30],
                         [24, 25, 27],
                         [30, 29, 28]]
print(voti[1])                      # una riga intera
print(voti[1][2])                   # riga 1, colonna 2
print(f"{len(voti)} righe, {len(voti[0])} colonne")
for riga in voti:
    print(riga)

# Passo 8 — Somma e media per riga
voti: list[list[int]] = [[26, 28, 30], [24, 25, 27], [30, 29, 28]]
for riga in voti:
    somma: int = 0                 # si azzera a ogni riga
    for v in riga:
        somma += v
    print(f"Somma {somma}, media {somma / len(riga):.2f}")

# Passo 9 — Somma e media per colonna
voti: list[list[int]] = [[26, 28, 30], [24, 25, 27], [30, 29, 28]]
for c in range(len(voti[0])):       # c = indice di colonna
    somma: int = 0
    for riga in voti:
        somma += riga[c]            # l'elemento di colonna c
    print(f"Colonna {c}: media {somma / len(voti):.2f}")

# Passo 10 — Il massimo di una tabella
voti: list[list[int]] = [[26, 28, 30], [24, 25, 27], [30, 29, 28]]
massimo: int = voti[0][0]
riga_max: int = 0
col_max: int = 0
for r in range(len(voti)):
    for c in range(len(voti[r])):
        if voti[r][c] > massimo:
            massimo = voti[r][c]
            riga_max = r
            col_max = c
print(f"Massimo {massimo} in riga {riga_max}, colonna {col_max}")

# Passo 11 — Duplicati con due cicli
codici: list[int] = [4012, 3987, 4012, 4105]
for i in range(len(codici)):
    for j in range(i + 1, len(codici)):
        if codici[i] == codici[j]:   # stesso valore in due posizioni
            print(f"{codici[i]} compare in posizione {i} e {j}")

# Passo 12 — Scambiare due elementi
valori: list[int] = [30, 18, 25]
valori[0], valori[1] = valori[1], valori[0]   # scambio
print(valori)

sbagliata: list[int] = [30, 18, 25]
sbagliata[0] = sbagliata[1]        # il 30 è perso
sbagliata[1] = sbagliata[0]
print(sbagliata)

# Passo 13 — Il minimo da un punto in poi
def indice_minimo(valori: list[float], inizio: int) -> int:
    """Restituisce la posizione del minimo da inizio in poi."""
    pos: int = inizio                    # il minimo visto finora
    for k in range(inizio + 1, len(valori)):
        if valori[k] < valori[pos]:
            pos = k
    return pos

valori: list[float] = [27, 19, 30, 21, 24]
print(f"Minimo da 0: posizione {indice_minimo(valori, 0)}")
print(f"Minimo da 2: posizione {indice_minimo(valori, 2)}")
p: int = indice_minimo(valori, 0)
valori[0], valori[p] = valori[p], valori[0]
print(valori)

# Passo 14 — Un passaggio tra vicini
valori: list[float] = [27, 19, 30, 21, 24]
for k in range(len(valori) - 1):          # k da 0 a n - 2
    if valori[k] > valori[k + 1]:         # vicini nell'ordine sbagliato
        valori[k], valori[k + 1] = valori[k + 1], valori[k]
print(valori)

# Passo 15 — Inserire nel posto giusto
valori: list[float] = [19, 27, 30, 21, 24]
k: int = 3                         # i primi k elementi sono ordinati
x: float = valori[k]               # l'elemento da inserire
j: int = k - 1
while j >= 0 and valori[j] > x:    # finché c'è un maggiore a sinistra
    valori[j + 1] = valori[j]      # lo sposto a destra
    j -= 1
valori[j + 1] = x                  # il posto libero è j + 1
print(valori)
print()


# ============================================================================
# ESERCIZIO 1: I due studenti più vicini — coppie_vicine.py
# ============================================================================
print("--- Esercizio 1: I due studenti più vicini ---")
def coppia_piu_vicina(studenti: list[tuple[str, int]]) -> tuple[str, str, int]:
    """Restituisce i due studenti con i voti più vicini e la differenza."""
    nome_a: str = studenti[0][0]
    nome_b: str = studenti[1][0]
    migliore: int = abs(studenti[0][1] - studenti[1][1])
    for i in range(len(studenti)):
        for j in range(i + 1, len(studenti)):
            differenza: int = abs(studenti[i][1] - studenti[j][1])
            if differenza < migliore:
                migliore = differenza
                nome_a = studenti[i][0]
                nome_b = studenti[j][0]
    return nome_a, nome_b, migliore


studenti: list[tuple[str, int]] = [("Anna", 27), ("Marco", 22),
                                   ("Giulia", 30), ("Luca", 25),
                                   ("Sara", 28)]
coppie: int = 0
for i in range(len(studenti)):
    for j in range(i + 1, len(studenti)):
        coppie += 1
        differenza: int = abs(studenti[i][1] - studenti[j][1])
        if differenza <= 2:
            print(f"{studenti[i][0]} e {studenti[j][0]}: differenza {differenza}")
print(f"Coppie confrontate: {coppie}")
a, b, d = coppia_piu_vicina(studenti)
print(f"Più vicini: {a} e {b} (differenza {d})")
print()


# ============================================================================
# ESERCIZIO 2: La tabella dei voti — tabella_voti.py
# ============================================================================
print("--- Esercizio 2: La tabella dei voti ---")
def medie_righe(tabella: list[list[int]]) -> list[float]:
    """Media di ogni riga."""
    medie: list[float] = []
    for riga in tabella:
        somma: int = 0
        for voto in riga:
            somma += voto
        medie.append(somma / len(riga))
    return medie


def medie_colonne(tabella: list[list[int]]) -> list[float]:
    """Media di ogni colonna."""
    medie: list[float] = []
    for c in range(len(tabella[0])):
        somma: int = 0
        for riga in tabella:
            somma += riga[c]
        medie.append(somma / len(tabella))
    return medie


def posizione_massimo(tabella: list[list[int]]) -> tuple[int, int]:
    """Restituisce riga e colonna del valore più alto."""
    riga_max: int = 0
    col_max: int = 0
    for r in range(len(tabella)):
        for c in range(len(tabella[r])):
            if tabella[r][c] > tabella[riga_max][col_max]:
                riga_max = r
                col_max = c
    return riga_max, col_max


esami: list[str] = ["Analisi", "Statistica", "Informatica"]
nomi: list[str] = ["Anna", "Marco", "Giulia", "Luca"]
tabella: list[list[int]] = [[23, 27, 25],
                            [29, 30, 28],
                            [21, 24, 26],
                            [27, 26, 29]]

per_studente: list[float] = medie_righe(tabella)
for k in range(len(nomi)):
    print(f"{nomi[k]}: {per_studente[k]:.2f}")
per_esame: list[float] = medie_colonne(tabella)
for k in range(len(esami)):
    print(f"{esami[k]}: {per_esame[k]:.2f}")
r, c = posizione_massimo(tabella)
print(f"Voto massimo: {tabella[r][c]}, {nomi[r]} in {esami[c]}")
print(f"Esame più difficile: {esami[per_esame.index(min(per_esame))]}")
print()


# ============================================================================
# ESERCIZIO 3: Tre modi di ordinare — tre_ordinamenti.py
# ============================================================================
print("--- Esercizio 3: Tre modi di ordinare ---")
def selection_sort(valori: list[float]) -> None:
    """Ordina sul posto: a ogni giro porta il minimo in posizione i."""
    n: int = len(valori)
    for i in range(n - 1):
        pos: int = i                       # posizione del minimo da i in poi
        for j in range(i + 1, n):
            if valori[j] < valori[pos]:
                pos = j
        valori[i], valori[pos] = valori[pos], valori[i]


def bubble_sort(valori: list[float]) -> None:
    """Ordina sul posto: scambia i vicini fuori ordine, finché serve."""
    n: int = len(valori)
    for passaggio in range(n - 1):
        scambiato: bool = False
        for k in range(n - 1 - passaggio):
            if valori[k] > valori[k + 1]:
                valori[k], valori[k + 1] = valori[k + 1], valori[k]
                scambiato = True
        if not scambiato:                  # nessuno scambio: già ordinata
            break


def insertion_sort(valori: list[float]) -> None:
    """Ordina sul posto: inserisce ogni elemento tra quelli già ordinati."""
    for k in range(1, len(valori)):
        x: float = valori[k]
        j: int = k - 1
        while j >= 0 and valori[j] > x:
            valori[j + 1] = valori[j]
            j -= 1
        valori[j + 1] = x


tempi: list[float] = [35.0, 12.5, 50.0, 20.0, 18.5, 41.0]
copia: list[float] = tempi.copy()
selection_sort(copia)
print(f"selection_sort: {copia} {copia == sorted(tempi)}")
copia = tempi.copy()
bubble_sort(copia)
print(f"bubble_sort: {copia} {copia == sorted(tempi)}")
copia = tempi.copy()
insertion_sort(copia)
print(f"insertion_sort: {copia} {copia == sorted(tempi)}")
print(f"Originale: {tempi}")
print()


# ============================================================================
# ESERCIZIO 4: Classifica del corso — classifica.py
# ============================================================================
print("--- Esercizio 4: Classifica del corso ---")
def ordina_decrescente(valori: list[float]) -> None:
    """Ordina sul posto dal più grande al più piccolo."""
    n: int = len(valori)
    for i in range(n - 1):
        pos: int = i                       # posizione del massimo da i in poi
        for j in range(i + 1, n):
            if valori[j] > valori[pos]:    # cambia solo il confronto
                pos = j
        valori[i], valori[pos] = valori[pos], valori[i]


def ordina_per_media(studenti: list[tuple[str, float]]) -> None:
    """Insertion sort sul posto: media decrescente."""
    for k in range(1, len(studenti)):
        s: tuple[str, float] = studenti[k]
        j: int = k - 1
        while j >= 0 and studenti[j][1] < s[1]:
            studenti[j + 1] = studenti[j]
            j -= 1
        studenti[j + 1] = s


def ordina_per_nome(studenti: list[tuple[str, float]]) -> None:
    """Insertion sort sul posto: nome in ordine alfabetico."""
    for k in range(1, len(studenti)):
        s: tuple[str, float] = studenti[k]
        j: int = k - 1
        while j >= 0 and studenti[j][0] > s[0]:
            studenti[j + 1] = studenti[j]
            j -= 1
        studenti[j + 1] = s


voti: list[int] = [24, 30, 18, 27, 22]
ordina_decrescente(voti)
print(f"Voti decrescenti: {voti}")

studenti: list[tuple[str, float]] = [("Marco", 26.4), ("Anna", 28.1),
                                     ("Sara", 27.2), ("Luca", 24.9),
                                     ("Giulia", 29.3)]
ordina_per_media(studenti)
for k in range(len(studenti)):
    print(f"{k + 1}. {studenti[k][0]}: {studenti[k][1]:.2f}")
ordina_per_nome(studenti)
nomi: list[str] = [s[0] for s in studenti]
print(f"Per nome: {', '.join(nomi)}")
print()


# ============================================================================
# CHALLENGE MERCATI E FINANZA: titoli a confronto — ch_mercati.py
# ============================================================================
print("--- Challenge Mercati e finanza: Titoli a confronto ---")
def medie_righe(tabella: list[list[float]]) -> list[float]:
    """Media di ogni riga."""
    medie: list[float] = []
    for riga in tabella:
        somma: float = 0.0
        for x in riga:
            somma += x
        medie.append(somma / len(riga))
    return medie


def medie_colonne(tabella: list[list[float]]) -> list[float]:
    """Media di ogni colonna."""
    medie: list[float] = []
    for c in range(len(tabella[0])):
        somma: float = 0.0
        for riga in tabella:
            somma += riga[c]
        medie.append(somma / len(tabella))
    return medie


def coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]:
    """Restituisce i due nomi con le medie più vicine e la differenza."""
    nome_a: str = nomi[0]
    nome_b: str = nomi[1]
    migliore: float = abs(medie[0] - medie[1])
    for i in range(len(nomi)):
        for j in range(i + 1, len(nomi)):
            differenza: float = abs(medie[i] - medie[j])
            if differenza < migliore:
                migliore = differenza
                nome_a = nomi[i]
                nome_b = nomi[j]
    return nome_a, nome_b, migliore


def ordina_decrescente(coppie: list[tuple[str, float]]) -> None:
    """Selection sort sul posto: media (secondo campo) decrescente."""
    n: int = len(coppie)
    for i in range(n - 1):
        pos: int = i
        for j in range(i + 1, n):
            if coppie[j][1] > coppie[pos][1]:
                pos = j
        coppie[i], coppie[pos] = coppie[pos], coppie[i]


nomi: list[str] = ["ENRG", "BANK", "TECH", "MIB"]
colonne: list[str] = ["01/12", "02/12", "03/12", "04/12"]
tabella: list[list[float]] = [[2.1, 0.6, -1.4, 1.3],
                                [-1.6, 1.4, 0.8, -0.2],
                                [2.4, 1.2, -0.8, 1.4],
                                [0.9, -0.5, 1.1, 0.3]]

per_riga: list[float] = medie_righe(tabella)
for k in range(len(nomi)):
    print(f"{nomi[k]}: rendimento medio {per_riga[k]:.2f}%")
per_colonna: list[float] = medie_colonne(tabella)
for k in range(len(colonne)):
    print(f"{colonne[k]}: media del mercato {per_colonna[k]:.2f}%")
a, b, d = coppia_vicina(nomi, per_riga)
print(f"Titoli più simili: {a} e {b} (differenza {d:.2f})")
classifica: list[tuple[str, float]] = []
for k in range(len(nomi)):
    classifica.append((nomi[k], per_riga[k]))
ordina_decrescente(classifica)
for k in range(len(classifica)):
    print(f"{k + 1}. {classifica[k][0]}: {classifica[k][1]:.2f}")
valori: list[float] = [c[1] for c in classifica]
print(f"Uguale a sorted: {valori == sorted(per_riga, reverse=True)}")
print()


# ============================================================================
# CHALLENGE SPORT: il campionato a punti — ch_sport.py
# ============================================================================
print("--- Challenge Sport: Il campionato a punti ---")
def medie_righe(tabella: list[list[float]]) -> list[float]:
    """Media di ogni riga."""
    medie: list[float] = []
    for riga in tabella:
        somma: float = 0.0
        for x in riga:
            somma += x
        medie.append(somma / len(riga))
    return medie


def medie_colonne(tabella: list[list[float]]) -> list[float]:
    """Media di ogni colonna."""
    medie: list[float] = []
    for c in range(len(tabella[0])):
        somma: float = 0.0
        for riga in tabella:
            somma += riga[c]
        medie.append(somma / len(tabella))
    return medie


def coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]:
    """Restituisce i due nomi con le medie più vicine e la differenza."""
    nome_a: str = nomi[0]
    nome_b: str = nomi[1]
    migliore: float = abs(medie[0] - medie[1])
    for i in range(len(nomi)):
        for j in range(i + 1, len(nomi)):
            differenza: float = abs(medie[i] - medie[j])
            if differenza < migliore:
                migliore = differenza
                nome_a = nomi[i]
                nome_b = nomi[j]
    return nome_a, nome_b, migliore


def ordina_decrescente(coppie: list[tuple[str, float]]) -> None:
    """Selection sort sul posto: media (secondo campo) decrescente."""
    n: int = len(coppie)
    for i in range(n - 1):
        pos: int = i
        for j in range(i + 1, n):
            if coppie[j][1] > coppie[pos][1]:
                pos = j
        coppie[i], coppie[pos] = coppie[pos], coppie[i]


nomi: list[str] = ["Ferri", "Lanza", "Moro", "Neri"]
colonne: list[str] = ["Gara 1", "Gara 2", "Gara 3", "Gara 4"]
tabella: list[list[float]] = [[25, 18, 15, 25],
                                [18, 25, 12, 16],
                                [15, 12, 25, 18],
                                [12, 15, 18, 10]]

per_riga: list[float] = medie_righe(tabella)
for k in range(len(nomi)):
    print(f"{nomi[k]}: {per_riga[k]:.2f} punti a gara")
per_colonna: list[float] = medie_colonne(tabella)
for k in range(len(colonne)):
    print(f"{colonne[k]}: {per_colonna[k]:.2f} punti in media")
a, b, d = coppia_vicina(nomi, per_riga)
print(f"Piloti più vicini: {a} e {b} (differenza {d:.2f})")
classifica: list[tuple[str, float]] = []
for k in range(len(nomi)):
    classifica.append((nomi[k], per_riga[k]))
ordina_decrescente(classifica)
for k in range(len(classifica)):
    print(f"{k + 1}. {classifica[k][0]}: {classifica[k][1]:.2f}")
valori: list[float] = [c[1] for c in classifica]
print(f"Uguale a sorted: {valori == sorted(per_riga, reverse=True)}")
print()


# ============================================================================
# CHALLENGE IMPRESE E MARKETING: le vendite a settimane — ch_negozio.py
# ============================================================================
print("--- Challenge Imprese e marketing: Le vendite a settimane ---")
def medie_righe(tabella: list[list[float]]) -> list[float]:
    """Media di ogni riga."""
    medie: list[float] = []
    for riga in tabella:
        somma: float = 0.0
        for x in riga:
            somma += x
        medie.append(somma / len(riga))
    return medie


def medie_colonne(tabella: list[list[float]]) -> list[float]:
    """Media di ogni colonna."""
    medie: list[float] = []
    for c in range(len(tabella[0])):
        somma: float = 0.0
        for riga in tabella:
            somma += riga[c]
        medie.append(somma / len(tabella))
    return medie


def coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]:
    """Restituisce i due nomi con le medie più vicine e la differenza."""
    nome_a: str = nomi[0]
    nome_b: str = nomi[1]
    migliore: float = abs(medie[0] - medie[1])
    for i in range(len(nomi)):
        for j in range(i + 1, len(nomi)):
            differenza: float = abs(medie[i] - medie[j])
            if differenza < migliore:
                migliore = differenza
                nome_a = nomi[i]
                nome_b = nomi[j]
    return nome_a, nome_b, migliore


def ordina_decrescente(coppie: list[tuple[str, float]]) -> None:
    """Selection sort sul posto: media (secondo campo) decrescente."""
    n: int = len(coppie)
    for i in range(n - 1):
        pos: int = i
        for j in range(i + 1, n):
            if coppie[j][1] > coppie[pos][1]:
                pos = j
        coppie[i], coppie[pos] = coppie[pos], coppie[i]


nomi: list[str] = ["zaino", "borraccia", "quaderno", "cuffie"]
colonne: list[str] = ["Sett. 1", "Sett. 2", "Sett. 3", "Sett. 4"]
tabella: list[list[float]] = [[3, 5, 4, 6],
                                [10, 8, 12, 9],
                                [30, 25, 30, 27],
                                [2, 4, 2, 5]]

per_riga: list[float] = medie_righe(tabella)
for k in range(len(nomi)):
    print(f"{nomi[k]}: {per_riga[k]:.2f} pezzi a settimana")
per_colonna: list[float] = medie_colonne(tabella)
for k in range(len(colonne)):
    print(f"{colonne[k]}: {per_colonna[k]:.2f} pezzi per prodotto")
a, b, d = coppia_vicina(nomi, per_riga)
print(f"Prodotti più vicini: {a} e {b} (differenza {d:.2f})")
classifica: list[tuple[str, float]] = []
for k in range(len(nomi)):
    classifica.append((nomi[k], per_riga[k]))
ordina_decrescente(classifica)
for k in range(len(classifica)):
    print(f"{k + 1}. {classifica[k][0]}: {classifica[k][1]:.2f}")
valori: list[float] = [c[1] for c in classifica]
print(f"Uguale a sorted: {valori == sorted(per_riga, reverse=True)}")
print()


# ============================================================================
# CHALLENGE SALUTE E SCIENZA: le visite dello studio — ch_salute.py
# ============================================================================
print("--- Challenge Salute e scienza: Le visite dello studio ---")
def medie_righe(tabella: list[list[float]]) -> list[float]:
    """Media di ogni riga."""
    medie: list[float] = []
    for riga in tabella:
        somma: float = 0.0
        for x in riga:
            somma += x
        medie.append(somma / len(riga))
    return medie


def medie_colonne(tabella: list[list[float]]) -> list[float]:
    """Media di ogni colonna."""
    medie: list[float] = []
    for c in range(len(tabella[0])):
        somma: float = 0.0
        for riga in tabella:
            somma += riga[c]
        medie.append(somma / len(tabella))
    return medie


def coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]:
    """Restituisce i due nomi con le medie più vicine e la differenza."""
    nome_a: str = nomi[0]
    nome_b: str = nomi[1]
    migliore: float = abs(medie[0] - medie[1])
    for i in range(len(nomi)):
        for j in range(i + 1, len(nomi)):
            differenza: float = abs(medie[i] - medie[j])
            if differenza < migliore:
                migliore = differenza
                nome_a = nomi[i]
                nome_b = nomi[j]
    return nome_a, nome_b, migliore


def ordina_decrescente(coppie: list[tuple[str, float]]) -> None:
    """Selection sort sul posto: media (secondo campo) decrescente."""
    n: int = len(coppie)
    for i in range(n - 1):
        pos: int = i
        for j in range(i + 1, n):
            if coppie[j][1] > coppie[pos][1]:
                pos = j
        coppie[i], coppie[pos] = coppie[pos], coppie[i]


nomi: list[str] = ["P01", "P02", "P03", "P04"]
colonne: list[str] = ["Visita 1", "Visita 2", "Visita 3", "Visita 4"]
tabella: list[list[float]] = [[152, 146, 138, 135],
                                [148, 147, 145, 146],
                                [160, 151, 149, 144],
                                [155, 150, 144, 142]]

per_riga: list[float] = medie_righe(tabella)
for k in range(len(nomi)):
    print(f"{nomi[k]}: pressione media {per_riga[k]:.2f} mmHg")
per_colonna: list[float] = medie_colonne(tabella)
for k in range(len(colonne)):
    print(f"{colonne[k]}: {per_colonna[k]:.2f} mmHg in media")
a, b, d = coppia_vicina(nomi, per_riga)
print(f"Pazienti più simili: {a} e {b} (differenza {d:.2f})")
classifica: list[tuple[str, float]] = []
for k in range(len(nomi)):
    classifica.append((nomi[k], per_riga[k]))
ordina_decrescente(classifica)
for k in range(len(classifica)):
    print(f"{k + 1}. {classifica[k][0]}: {classifica[k][1]:.2f}")
valori: list[float] = [c[1] for c in classifica]
print(f"Uguale a sorted: {valori == sorted(per_riga, reverse=True)}")
print()


# ============================================================================
# CHALLENGE CASO E PROBABILITÀ: il torneo dei dadi — ch_probabilita.py
# ============================================================================
print("--- Challenge Caso e probabilità: Il torneo dei dadi ---")
def medie_righe(tabella: list[list[float]]) -> list[float]:
    """Media di ogni riga."""
    medie: list[float] = []
    for riga in tabella:
        somma: float = 0.0
        for x in riga:
            somma += x
        medie.append(somma / len(riga))
    return medie


def medie_colonne(tabella: list[list[float]]) -> list[float]:
    """Media di ogni colonna."""
    medie: list[float] = []
    for c in range(len(tabella[0])):
        somma: float = 0.0
        for riga in tabella:
            somma += riga[c]
        medie.append(somma / len(tabella))
    return medie


def coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]:
    """Restituisce i due nomi con le medie più vicine e la differenza."""
    nome_a: str = nomi[0]
    nome_b: str = nomi[1]
    migliore: float = abs(medie[0] - medie[1])
    for i in range(len(nomi)):
        for j in range(i + 1, len(nomi)):
            differenza: float = abs(medie[i] - medie[j])
            if differenza < migliore:
                migliore = differenza
                nome_a = nomi[i]
                nome_b = nomi[j]
    return nome_a, nome_b, migliore


def ordina_decrescente(coppie: list[tuple[str, float]]) -> None:
    """Selection sort sul posto: media (secondo campo) decrescente."""
    n: int = len(coppie)
    for i in range(n - 1):
        pos: int = i
        for j in range(i + 1, n):
            if coppie[j][1] > coppie[pos][1]:
                pos = j
        coppie[i], coppie[pos] = coppie[pos], coppie[i]


nomi: list[str] = ["Ada", "Bea", "Ciro", "Dino"]
colonne: list[str] = ["Round 1", "Round 2", "Round 3", "Round 4"]
tabella: list[list[float]] = [[7, 3, 11, 8],
                                [12, 7, 4, 7],
                                [5, 9, 6, 12],
                                [8, 2, 9, 5]]

per_riga: list[float] = medie_righe(tabella)
for k in range(len(nomi)):
    print(f"{nomi[k]}: somma media {per_riga[k]:.2f}")
per_colonna: list[float] = medie_colonne(tabella)
for k in range(len(colonne)):
    print(f"{colonne[k]}: somma media {per_colonna[k]:.2f}")
a, b, d = coppia_vicina(nomi, per_riga)
print(f"Giocatori più vicini: {a} e {b} (differenza {d:.2f})")
classifica: list[tuple[str, float]] = []
for k in range(len(nomi)):
    classifica.append((nomi[k], per_riga[k]))
ordina_decrescente(classifica)
for k in range(len(classifica)):
    print(f"{k + 1}. {classifica[k][0]}: {classifica[k][1]:.2f}")
valori: list[float] = [c[1] for c in classifica]
print(f"Uguale a sorted: {valori == sorted(per_riga, reverse=True)}")
print()


# ============================================================================
# EXTRA 1: badge duplicati — duplicati.py
# ============================================================================
print("--- Extra 1: Badge duplicati ---")
def duplicati(valori: list[int]) -> list[int]:
    """Restituisce i valori che compaiono più volte, ognuno una volta."""
    trovati: list[int] = []
    for i in range(len(valori)):
        for j in range(i + 1, len(valori)):
            if valori[i] == valori[j] and valori[i] not in trovati:
                trovati.append(valori[i])
    return trovati


def posizioni(valori: list[int], v: int) -> list[int]:
    """Restituisce le posizioni in cui compare v."""
    return [k for k in range(len(valori)) if valori[k] == v]


def senza_duplicati(valori: list[int]) -> list[int]:
    """Tiene la prima occorrenza di ogni valore."""
    risultato: list[int] = []
    for v in valori:
        if v not in risultato:
            risultato.append(v)
    return risultato


codici: list[int] = [4012, 3987, 4012, 4105, 3987, 4012, 4200]
for v in duplicati(codici):
    print(f"{v}: posizioni {posizioni(codici, v)}")
puliti: list[int] = senza_duplicati(codici)
print(f"Codici da togliere: {len(codici) - len(puliti)}")
print(f"Senza duplicati: {puliti}")
print()


# ============================================================================
# EXTRA 2: quanti confronti — confronti.py
# ============================================================================
print("--- Extra 2: Quanti confronti ---")
def selection_sort_conta(valori: list[int]) -> int:
    """Selection sort sul posto; restituisce i confronti fatti."""
    confronti: int = 0
    n: int = len(valori)
    for i in range(n - 1):
        pos: int = i
        for j in range(i + 1, n):
            confronti += 1
            if valori[j] < valori[pos]:
                pos = j
        valori[i], valori[pos] = valori[pos], valori[i]
    return confronti


def bubble_sort_conta(valori: list[int]) -> int:
    """Bubble sort con uscita anticipata; restituisce i confronti fatti."""
    confronti: int = 0
    n: int = len(valori)
    for passaggio in range(n - 1):
        scambiato: bool = False
        for k in range(n - 1 - passaggio):
            confronti += 1
            if valori[k] > valori[k + 1]:
                valori[k], valori[k + 1] = valori[k + 1], valori[k]
                scambiato = True
        if not scambiato:
            break
    return confronti


def insertion_sort_conta(valori: list[int]) -> int:
    """Insertion sort sul posto; restituisce i confronti fatti."""
    confronti: int = 0
    for k in range(1, len(valori)):
        x: int = valori[k]
        j: int = k - 1
        while j >= 0:
            confronti += 1
            if valori[j] > x:
                valori[j + 1] = valori[j]
                j -= 1
            else:
                break
        valori[j + 1] = x
    return confronti


casuale: list[int] = [35, 12, 50, 20, 18, 41, 27, 9]
ordinata: list[int] = sorted(casuale)
inversa: list[int] = ordinata[::-1]
print(f"selection: {selection_sort_conta(casuale.copy())} {selection_sort_conta(ordinata.copy())} {selection_sort_conta(inversa.copy())}")
print(f"bubble: {bubble_sort_conta(casuale.copy())} {bubble_sort_conta(ordinata.copy())} {bubble_sort_conta(inversa.copy())}")
print(f"insertion: {insertion_sort_conta(casuale.copy())} {insertion_sort_conta(ordinata.copy())} {insertion_sort_conta(inversa.copy())}")
print()


# ============================================================================
# EXTRA 3: una tabella di contingenza — contingenza.py
# ============================================================================
print("--- Extra 3: Una tabella di contingenza ---")
def totali_righe(tabella: list[list[int]]) -> list[int]:
    """Somma di ogni riga."""
    totali: list[int] = []
    for riga in tabella:
        somma: int = 0
        for x in riga:
            somma += x
        totali.append(somma)
    return totali


def totali_colonne(tabella: list[list[int]]) -> list[int]:
    """Somma di ogni colonna."""
    totali: list[int] = []
    for c in range(len(tabella[0])):
        somma: int = 0
        for riga in tabella:
            somma += riga[c]
        totali.append(somma)
    return totali


righe: list[str] = ["frequentanti", "non frequentanti"]
esiti: list[str] = ["non superato", "18-24", "25-30"]
tabella: list[list[int]] = [[4, 12, 14],
                            [9, 8, 3]]
per_riga: list[int] = totali_righe(tabella)
for r in range(len(tabella)):
    parti: list[str] = []
    for c in range(len(esiti)):
        parti.append(f"{esiti[c]} {tabella[r][c] / per_riga[r]:.1%}")
    print(f"{righe[r]}: totale {per_riga[r]}, " + ", ".join(parti))
print(f"Totali per esito: {totali_colonne(tabella)}")
print(f"Totale generale: {sum(per_riga)}")
print()


# ============================================================================
# EXTRA 4: pari merito in classifica — pari_merito.py
# ============================================================================
print("--- Extra 4: Pari merito in classifica ---")
def viene_prima(a: tuple[str, float], b: tuple[str, float]) -> bool:
    """Vero se a va prima di b: media più alta, poi nome alfabetico."""
    if a[1] != b[1]:
        return a[1] > b[1]
    return a[0] < b[0]


def ordina(studenti: list[tuple[str, float]]) -> None:
    """Selection sort sul posto, con il criterio viene_prima."""
    n: int = len(studenti)
    for i in range(n - 1):
        pos: int = i
        for j in range(i + 1, n):
            if viene_prima(studenti[j], studenti[pos]):
                pos = j
        studenti[i], studenti[pos] = studenti[pos], studenti[i]


studenti: list[tuple[str, float]] = [("Marco", 26.4), ("Anna", 28.1),
                                     ("Sara", 26.4), ("Luca", 24.9),
                                     ("Giulia", 28.1)]
ordina(studenti)
for k in range(len(studenti)):
    print(f"{k + 1}. {studenti[k][0]}: {studenti[k][1]:.2f}")
print()
