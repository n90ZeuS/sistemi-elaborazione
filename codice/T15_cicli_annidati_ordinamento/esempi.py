# T15 — Cicli annidati e ordinamento
# Esempi per la lezione frontale 15
# Prima parte: coppie, tabelle come liste di liste, quante volte gira il corpo
# Seconda parte: selection, bubble e insertion sort, confronti, decrescente, tuple
# In fondo: «Per approfondire» (rango, duplicati, contingenza, finestre, stabilità, mediana)

# =============================================================================
# PRIMA PARTE — CICLI ANNIDATI
# =============================================================================

# =============================================================================
# 1. Un ciclo dentro un altro
# =============================================================================
print("--- 1. Un ciclo dentro un altro ---")

nomi: list[str] = ["Anna", "Marco", "Luca"]
esami: list[str] = ["Statistica", "Informatica"]

giri: int = 0
for nome in nomi:
    for esame in esami:
        print(f"  {nome} - {esame}")
        giri += 1

# Il corpo del ciclo interno gira len(nomi) * len(esami) volte
assert giri == len(nomi) * len(esami) == 6
print(f"  Il corpo interno è girato {giri} volte")

# Seguire i valori di i e j a ogni giro
traccia: list[tuple[int, int]] = []
for i in range(3):
    for j in range(2):
        traccia.append((i, j))
        print(f"  i = {i}, j = {j}")
# i resta fermo mentre j fa un giro completo
assert traccia == [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1)]


# =============================================================================
# 2. Tutte le coppie (i, j)
# =============================================================================
print("\n--- 2. Tutte le coppie (i, j) ---")

voti: list[int] = [24, 30, 27, 21]

coppie_tutte: int = 0
for i in range(len(voti)):
    for j in range(len(voti)):
        coppie_tutte += 1
        if i == j:
            print(f"  ({i}, {j}) -> uno studente confrontato con sé stesso")
assert coppie_tutte == 4 * 4

print(f"  Coppie (i, j) totali: {coppie_tutte}")
print("  Di queste, 4 hanno i == j e le altre si ripetono: (0, 1) e (1, 0)")


# =============================================================================
# 3. Coppie senza ripetizioni: j parte da i + 1
# =============================================================================
print("\n--- 3. Coppie senza ripetizioni ---")

coppie_distinte: int = 0
for i in range(len(voti)):
    for j in range(i + 1, len(voti)):
        coppie_distinte += 1
        print(f"  ({i}, {j}) -> {voti[i]} e {voti[j]}")

n: int = len(voti)
assert coppie_distinte == n * (n - 1) // 2 == 6
print(f"  Coppie distinte: {coppie_distinte} = {n} * {n - 1} / 2")


# =============================================================================
# 4. Contare le coppie con voti vicini
# =============================================================================
print("\n--- 4. Coppie con voti vicini ---")

voti_6: list[int] = [24, 30, 27, 21, 28, 26]
vicine: int = 0
for i in range(len(voti_6)):
    for j in range(i + 1, len(voti_6)):
        if abs(voti_6[i] - voti_6[j]) <= 2:
            print(f"  {voti_6[i]} e {voti_6[j]}")
            vicine += 1
assert vicine == 5
print(f"  Coppie con voti vicini: {vicine} su {len(voti_6) * (len(voti_6) - 1) // 2}")


# =============================================================================
# 5. La coppia di tempi più vicina
# =============================================================================
print("\n--- 5. Coppia più vicina ---")


def coppia_piu_vicina(valori: list[float]) -> tuple[float, float]:
    """Restituisce i due valori (in posizioni diverse) con la differenza minima."""
    migliore: tuple[float, float] = (valori[0], valori[1])
    minima: float = abs(valori[0] - valori[1])
    for i in range(len(valori)):
        for j in range(i + 1, len(valori)):
            differenza: float = abs(valori[i] - valori[j])
            if differenza < minima:
                minima = differenza
                migliore = (valori[i], valori[j])
    return migliore


tempi: list[float] = [12.4, 11.8, 13.1, 11.9, 12.9]
a, b = coppia_piu_vicina(tempi)
assert (a, b) == (11.8, 11.9)
print(f"  Tempi sui 100 m: {tempi}")
print(f"  Più vicini: {a} e {b} (differenza {abs(a - b):.2f})")


# =============================================================================
# 6. Tabelle come liste di liste: somme e medie
# =============================================================================
print("\n--- 6. Tabelle: righe e colonne ---")

# Una riga per studente, una colonna per esame
tabella: list[list[int]] = [
    [28, 30, 25],
    [24, 27, 29],
    [30, 26, 22],
    [21, 25, 27],
]

assert tabella[0][2] == 25   # prima riga, terza colonna
assert tabella[2][0] == 30   # terza riga, prima colonna
righe: int = len(tabella)
colonne: int = len(tabella[0])
print(f"  Tabella {righe} x {colonne}, tabella[1][2] = {tabella[1][2]}")

# Somma per riga: un ciclo sulle righe, uno sulle colonne
somme_righe: list[int] = []
for r in range(righe):
    somma: int = 0
    for c in range(colonne):
        somma += tabella[r][c]
    somme_righe.append(somma)
assert somme_righe == [83, 80, 78, 73]

# Somma per colonna: stesso schema, ma i due cicli cambiano ruolo
somme_colonne: list[int] = []
for c in range(colonne):
    somma = 0
    for r in range(righe):
        somma += tabella[r][c]
    somme_colonne.append(somma)
assert somme_colonne == [103, 108, 103]

print(f"  Somme per riga:    {somme_righe}")
print(f"  Somme per colonna: {somme_colonne}")
for c in range(colonne):
    print(f"  Media dell'esame {c}: {somme_colonne[c] / righe:.2f}")
for r in range(righe):
    print(f"  Media dello studente {r}: {somme_righe[r] / colonne:.2f}")

# Si può anche scorrere direttamente le righe, senza indici
totale: int = 0
for riga in tabella:
    for voto in riga:
        totale += voto
assert totale == sum(somme_righe) == 314
print(f"  Somma di tutta la tabella: {totale}")


# =============================================================================
# 7. Il massimo di una tabella e la sua posizione
# =============================================================================
print("\n--- 7. Massimo di una tabella ---")

massimo: int = tabella[0][0]
riga_max: int = 0
colonna_max: int = 0
for r in range(righe):
    for c in range(colonne):
        if tabella[r][c] > massimo:
            massimo = tabella[r][c]
            riga_max = r
            colonna_max = c

assert (massimo, riga_max, colonna_max) == (30, 0, 1)
print(f"  Massimo: {massimo} (riga {riga_max}, colonna {colonna_max})")


# =============================================================================
# 8. Azzerare l'accumulatore al posto giusto
# =============================================================================
print("\n--- 8. Dove si azzera la somma ---")

sbagliate: list[int] = []
somma_s: int = 0                  # SBAGLIATO: azzerata una volta sola
for riga_t in tabella:
    for voto in riga_t:
        somma_s += voto
    sbagliate.append(somma_s)
assert sbagliate == [83, 163, 241, 314]

giuste: list[int] = []
for riga_t in tabella:
    somma_g: int = 0              # GIUSTO: azzerata a ogni giro esterno
    for voto in riga_t:
        somma_g += voto
    giuste.append(somma_g)
assert giuste == [83, 80, 78, 73]
print(f"  Somma azzerata fuori dai cicli: {sbagliate}")
print(f"  Somma azzerata dentro il ciclo esterno: {giuste}")


# =============================================================================
# SECONDA PARTE — ALGORITMI DI ORDINAMENTO
# =============================================================================

# =============================================================================
# 9. Lo scambio di due elementi
# =============================================================================
print("\n--- 9. Scambio di due elementi ---")

lista: list[int] = [22, 27, 18]
lista[0], lista[2] = lista[2], lista[0]
assert lista == [18, 27, 22]
print(f"  Con l'unpacking: {lista}")

sbagliata: list[int] = [22, 27, 18]
sbagliata[0] = sbagliata[2]
sbagliata[2] = sbagliata[0]
assert sbagliata == [18, 27, 18]      # il 22 è perso
print(f"  Con due assegnazioni: {sbagliata}  (il 22 è sparito)")


# =============================================================================
# 10. Selection sort
# =============================================================================
print("\n--- 10. Selection sort ---")


def selection_sort(valori: list[float]) -> None:
    """Ordina sul posto: a ogni giro porta il minimo del resto in posizione i."""
    n: int = len(valori)
    for i in range(n - 1):
        indice_minimo: int = i
        for j in range(i + 1, n):
            if valori[j] < valori[indice_minimo]:
                indice_minimo = j
        valori[i], valori[indice_minimo] = valori[indice_minimo], valori[i]


dati: list[float] = [22, 27, 18, 25, 30]
selection_sort(dati)
assert dati == [18, 22, 25, 27, 30]
print(f"  Ordinata: {dati}")

# Il primo giro nel dettaglio (i = 0)
dati = [22, 27, 18, 25, 30]
posizione_minimo: int = 0
for j in range(1, len(dati)):
    if dati[j] < dati[posizione_minimo]:
        posizione_minimo = j
    print(f"  j = {j}: valori[j] = {dati[j]}, indice_minimo = {posizione_minimo}")
dati[0], dati[posizione_minimo] = dati[posizione_minimo], dati[0]
assert dati == [18, 27, 22, 25, 30]
print(f"  Dopo il primo scambio: {dati}")


# =============================================================================
# 11. Bubble sort con uscita anticipata
# =============================================================================
print("\n--- 11. Bubble sort ---")


def bubble_sort(valori: list[float]) -> None:
    """Ordina sul posto scambiando le coppie vicine fuori posto."""
    n: int = len(valori)
    for passata in range(n - 1):
        scambi: bool = False
        for j in range(n - 1 - passata):
            if valori[j] > valori[j + 1]:
                valori[j], valori[j + 1] = valori[j + 1], valori[j]
                scambi = True
        if not scambi:
            break


dati = [22, 27, 18, 25, 30]
bubble_sort(dati)
assert dati == [18, 22, 25, 27, 30]
print(f"  Ordinata: {dati}")

# La prima passata nel dettaglio
dati = [22, 27, 18, 25, 30]
for j in range(len(dati) - 1):
    x: float = dati[j]
    y: float = dati[j + 1]
    if x > y:
        dati[j], dati[j + 1] = y, x
        esito: str = "scambio"
    else:
        esito = "a posto"
    print(f"  j = {j}: {x} e {y}, {esito}: {dati}")
assert dati == [22, 18, 25, 27, 30]


# =============================================================================
# 12. Insertion sort
# =============================================================================
print("\n--- 12. Insertion sort ---")


def insertion_sort(valori: list[float]) -> None:
    """Ordina sul posto: inserisce ogni valore nella parte già ordinata."""
    for i in range(1, len(valori)):
        corrente: float = valori[i]
        j: int = i - 1
        while j >= 0 and valori[j] > corrente:
            valori[j + 1] = valori[j]
            j -= 1
        valori[j + 1] = corrente


dati = [22, 27, 18, 25, 30]
insertion_sort(dati)
assert dati == [18, 22, 25, 27, 30]
print(f"  Ordinata: {dati}")

# Il giro i = 2 nel dettaglio
dati = [22, 27, 18, 25, 30]
corrente_d: float = dati[2]
pos: int = 1
while pos >= 0 and dati[pos] > corrente_d:
    dati[pos + 1] = dati[pos]
    pos -= 1
    print(f"  sposto a destra: {dati}")
dati[pos + 1] = corrente_d
print(f"  inserisco {corrente_d} in posizione {pos + 1}: {dati}")
assert dati == [18, 22, 27, 25, 30]


# =============================================================================
# 13. Contare i confronti
# =============================================================================
print("\n--- 13. Confronti ---")


def selection_sort_conta(valori: list[float]) -> int:
    """Selection sort che restituisce il numero di confronti."""
    confronti: int = 0
    n: int = len(valori)
    for i in range(n - 1):
        indice_minimo: int = i
        for j in range(i + 1, n):
            confronti += 1
            if valori[j] < valori[indice_minimo]:
                indice_minimo = j
        valori[i], valori[indice_minimo] = valori[indice_minimo], valori[i]
    return confronti


def bubble_sort_conta(valori: list[float]) -> int:
    """Bubble sort con uscita anticipata che restituisce il numero di confronti."""
    confronti: int = 0
    n: int = len(valori)
    for passata in range(n - 1):
        scambi: bool = False
        for j in range(n - 1 - passata):
            confronti += 1
            if valori[j] > valori[j + 1]:
                valori[j], valori[j + 1] = valori[j + 1], valori[j]
                scambi = True
        if not scambi:
            break
    return confronti


def insertion_sort_conta(valori: list[float]) -> int:
    """Insertion sort che restituisce il numero di confronti."""
    confronti: int = 0
    for i in range(1, len(valori)):
        corrente: float = valori[i]
        j: int = i - 1
        while j >= 0:
            confronti += 1
            if valori[j] <= corrente:
                break
            valori[j + 1] = valori[j]
            j -= 1
        valori[j + 1] = corrente
    return confronti


prove: list[list[float]] = [[1, 2, 3, 4, 5, 6], [6, 5, 4, 3, 2, 1], [3, 6, 1, 5, 2, 4]]
nomi_prove: list[str] = ["già ordinata", "inversa", "mescolata"]
attesi: list[tuple[int, int, int]] = [(15, 5, 5), (15, 15, 15), (15, 14, 12)]
for k in range(len(prove)):
    s: int = selection_sort_conta(prove[k].copy())
    bb: int = bubble_sort_conta(prove[k].copy())
    ins: int = insertion_sort_conta(prove[k].copy())
    assert (s, bb, ins) == attesi[k]
    print(f"  {nomi_prove[k]}: selection {s}, bubble {bb}, insertion {ins}")


# =============================================================================
# 14. Confronto con sorted() e .sort()
# =============================================================================
print("\n--- 14. Confronto con sorted() ---")

liste: list[list[float]] = [
    [22, 27, 18, 25, 30],
    [5, 4, 3, 2, 1],
    [1, 2, 3, 4, 5],
    [7, 7, 3, 7, 3],
    [12.5, 11.8, 12.5, 9.9],
    [4],
    [],
]
for prova in liste:
    atteso: list[float] = sorted(prova)
    ord_selection: list[float] = prova.copy()
    ord_bubble: list[float] = prova.copy()
    ord_insertion: list[float] = prova.copy()
    selection_sort(ord_selection)
    bubble_sort(ord_bubble)
    insertion_sort(ord_insertion)
    assert ord_selection == ord_bubble == ord_insertion == atteso
print(f"  {len(liste)} liste di prova: i tre algoritmi danno lo stesso risultato di sorted()")

originale: list[float] = [22, 27, 18, 25, 30]
nuova: list[float] = sorted(originale)   # nuova lista, l'originale non cambia
assert originale == [22, 27, 18, 25, 30]
originale.sort()                         # ordina sul posto
assert originale == nuova
print("  sorted() restituisce una nuova lista, .sort() ordina sul posto")


# =============================================================================
# 15. Ordine decrescente
# =============================================================================
print("\n--- 15. Ordine decrescente ---")


def selection_sort_decrescente(valori: list[float]) -> None:
    """Come selection_sort, ma cerca il massimo: basta cambiare il confronto."""
    n: int = len(valori)
    for i in range(n - 1):
        indice_massimo: int = i
        for j in range(i + 1, n):
            if valori[j] > valori[indice_massimo]:     # prima era <
                indice_massimo = j
        valori[i], valori[indice_massimo] = valori[indice_massimo], valori[i]


dati = [22, 27, 18, 25, 30]
selection_sort_decrescente(dati)
assert dati == [30, 27, 25, 22, 18]
print(f"  Decrescente: {dati}")


# =============================================================================
# 16. Ordinare tuple per un campo
# =============================================================================
print("\n--- 16. Tuple ordinate per un campo ---")


def insertion_sort_per_voto(studenti: list[tuple[str, float]]) -> None:
    """Insertion sort su tuple (nome, voto): si confronta il campo t[1]."""
    for i in range(1, len(studenti)):
        corrente: tuple[str, float] = studenti[i]
        j: int = i - 1
        while j >= 0 and studenti[j][1] > corrente[1]:
            studenti[j + 1] = studenti[j]
            j -= 1
        studenti[j + 1] = corrente


classe: list[tuple[str, float]] = [
    ("Anna", 27.5),
    ("Marco", 22.0),
    ("Luca", 30.0),
    ("Giulia", 24.5),
]
insertion_sort_per_voto(classe)
assert [nome for nome, voto in classe] == ["Marco", "Giulia", "Anna", "Luca"]
print("  Dal voto più basso al più alto:")
for nome, voto in classe:
    print(f"    {nome}: {voto:.2f}")


# =============================================================================
# PER APPROFONDIRE (studio autonomo)
# =============================================================================

# =============================================================================
# 17. Il rango: ogni elemento confrontato con tutti gli altri
# =============================================================================
print("\n--- 17. Rango ---")


def rango(valori: list[float]) -> list[int]:
    """Per ogni valore, quanti valori della lista sono strettamente minori."""
    ranghi: list[int] = []
    for i in range(len(valori)):
        minori: int = 0
        for j in range(len(valori)):     # j parte da 0: si guardano tutti gli altri
            if valori[j] < valori[i]:
                minori += 1
        ranghi.append(minori)
    return ranghi


voti_r: list[float] = [24, 30, 27, 21, 27]
assert rango(voti_r) == [1, 4, 2, 0, 2]
assert rango([]) == []
assert rango([5, 5, 5]) == [0, 0, 0]
print(f"  Voti:  {voti_r}")
print(f"  Rango: {rango(voti_r)}")
print("  Il rango è la posizione che il valore avrebbe dopo l'ordinamento")


# =============================================================================
# 18. Ricerca di duplicati
# =============================================================================
print("\n--- 18. Duplicati ---")


def duplicati(valori: list[int]) -> list[int]:
    """Restituisce i valori che compaiono almeno due volte, ciascuno una volta."""
    trovati: list[int] = []
    for i in range(len(valori)):
        for j in range(i + 1, len(valori)):
            if valori[i] == valori[j] and valori[i] not in trovati:
                trovati.append(valori[i])
    return trovati


matricole: list[int] = [1042, 1017, 1042, 1023, 1017, 1042, 1100]
assert duplicati(matricole) == [1042, 1017]
assert duplicati([1, 2, 3]) == []
print(f"  Matricole: {matricole}")
print(f"  Registrate più di una volta: {duplicati(matricole)}")


# =============================================================================
# 19. Tabella di contingenza
# =============================================================================
print("\n--- 19. Tabella di contingenza ---")

corsi: list[str] = ["Statistica", "Economia", "Statistica", "Statistica",
                    "Economia", "Economia", "Statistica", "Economia"]
esiti: list[str] = ["promosso", "respinto", "promosso", "respinto",
                    "promosso", "promosso", "promosso", "respinto"]
nomi_corsi: list[str] = ["Statistica", "Economia"]
nomi_esiti: list[str] = ["promosso", "respinto"]

contingenza: list[list[int]] = []
for corso in nomi_corsi:
    riga_c: list[int] = []
    for esito_c in nomi_esiti:
        conta: int = 0
        for k in range(len(corsi)):
            if corsi[k] == corso and esiti[k] == esito_c:
                conta += 1
        riga_c.append(conta)
    contingenza.append(riga_c)

assert contingenza == [[3, 1], [2, 2]]
for r in range(len(nomi_corsi)):
    print(f"  {nomi_corsi[r]}: {contingenza[r][0]} promossi, {contingenza[r][1]} respinti")


# =============================================================================
# 20. Una finestra di valori consecutivi
# =============================================================================
print("\n--- 20. Finestra con somma massima ---")


def finestra_massima(valori: list[int], k: int) -> int:
    """Posizione di inizio della finestra di k valori consecutivi con somma massima."""
    migliore: int = 0
    somma_massima: int = 0
    for i in range(len(valori) - k + 1):
        somma_f: int = 0
        for j in range(i, i + k):
            somma_f += valori[j]
        if i == 0 or somma_f > somma_massima:
            somma_massima = somma_f
            migliore = i
    return migliore


accessi: list[int] = [120, 95, 140, 180, 160, 90, 110]
for i in range(len(accessi) - 3 + 1):
    somma_w: int = 0
    for j in range(i, i + 3):
        somma_w += accessi[j]
    print(f"  Finestra da {i}: somma {somma_w}")
assert finestra_massima(accessi, 3) == 2
assert finestra_massima(accessi, 1) == 3
assert finestra_massima(accessi, 7) == 0
print(f"  Tre giorni migliori: dal giorno {finestra_massima(accessi, 3)}")


# =============================================================================
# 21. Mattoni: posizione del minimo e controllo dell'ordine
# =============================================================================
print("\n--- 21. indice_minimo_da e e_ordinata ---")


def indice_minimo_da(valori: list[float], inizio: int) -> int:
    """Posizione del valore più piccolo tra inizio e la fine della lista."""
    indice: int = inizio
    for j in range(inizio + 1, len(valori)):
        if valori[j] < valori[indice]:
            indice = j
    return indice


def e_ordinata(valori: list[float]) -> bool:
    """True se ogni valore è minore o uguale al successivo."""
    for i in range(len(valori) - 1):
        if valori[i] > valori[i + 1]:
            return False
    return True


def selection_sort_con_mattone(valori: list[float]) -> None:
    """Stessa idea di selection_sort, usando indice_minimo_da."""
    for i in range(len(valori) - 1):
        k: int = indice_minimo_da(valori, i)
        valori[i], valori[k] = valori[k], valori[i]


voti_m: list[float] = [22, 27, 18, 25, 30]
assert indice_minimo_da(voti_m, 0) == 2
assert indice_minimo_da(voti_m, 3) == 3
assert e_ordinata([18, 22, 25])
assert not e_ordinata([22, 27, 18, 25])
assert e_ordinata([])
selection_sort_con_mattone(voti_m)
assert e_ordinata(voti_m)
assert voti_m == [18, 22, 25, 27, 30]
print(f"  Ordinata con il mattone: {voti_m}")


# =============================================================================
# 22. Pari merito e stabilità
# =============================================================================
print("\n--- 22. Stabilità ---")


def selection_per_voto(studenti: list[tuple[str, float]]) -> None:
    """Selection sort su tuple, per voto crescente."""
    n: int = len(studenti)
    for i in range(n - 1):
        k: int = i
        for j in range(i + 1, n):
            if studenti[j][1] < studenti[k][1]:
                k = j
        studenti[i], studenti[k] = studenti[k], studenti[i]


esame: list[tuple[str, float]] = [("Anna", 27.0), ("Luca", 25.0), ("Marco", 27.0), ("Sara", 25.0)]
con_selection: list[tuple[str, float]] = esame.copy()
con_insertion: list[tuple[str, float]] = esame.copy()
selection_per_voto(con_selection)
insertion_sort_per_voto(con_insertion)
assert [nome for nome, voto in con_selection] == ["Luca", "Sara", "Marco", "Anna"]    # Anna e Marco invertiti
assert [nome for nome, voto in con_insertion] == ["Luca", "Sara", "Anna", "Marco"]    # ordine di partenza
print(f"  Selection sort: {[nome for nome, voto in con_selection]}")
print(f"  Insertion sort: {[nome for nome, voto in con_insertion]}")
print("  Con l'insertion sort i pari merito restano nell'ordine di partenza")


# =============================================================================
# 23. Applicazioni: mediana e valori più alti
# =============================================================================
print("\n--- 23. Mediana e valori più alti ---")


def mediana(valori: list[float]) -> float:
    """Ordina una copia e restituisce il valore centrale."""
    ordinati: list[float] = valori.copy()
    insertion_sort(ordinati)
    n: int = len(ordinati)
    if n % 2 == 1:
        return ordinati[n // 2]
    return (ordinati[n // 2 - 1] + ordinati[n // 2]) / 2


tempi_m: list[float] = [12.4, 11.8, 13.1, 11.9, 12.9, 12.2]
assert abs(mediana(tempi_m) - 12.3) < 1e-9
assert mediana([5, 1, 3]) == 3
assert tempi_m == [12.4, 11.8, 13.1, 11.9, 12.9, 12.2]      # la lista di partenza non cambia
print(f"  Mediana dei tempi: {mediana(tempi_m):.2f}")

punteggi: list[float] = [22, 27, 18, 25, 30, 24]
migliori: list[float] = punteggi.copy()
selection_sort_decrescente(migliori)
assert migliori[:3] == [30, 27, 25]
print(f"  I tre punteggi più alti: {migliori[:3]}")

print("\nTutti gli esempi eseguiti correttamente.")
