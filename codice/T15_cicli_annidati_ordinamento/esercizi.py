# T15 — Cicli annidati e ordinamento
# Esercizi per la lezione frontale 15
# In aula (A1-A3), poi base (1-3), intermedio (4-6), avanzato (7-9)

# =============================================================================
# Esercizio A1 (in aula): Coppie con voti vicini
# Contare le coppie di posizioni diverse (una volta sola) con differenza <= soglia.
# =============================================================================
print("--- Esercizio A1: Coppie con voti vicini ---")


def coppie_vicine(valori: list[int], soglia: int) -> int:
    """Conta le coppie (i < j) con abs(valori[i] - valori[j]) <= soglia."""
    conta: int = 0
    for i in range(len(valori)):
        for j in range(i + 1, len(valori)):
            if abs(valori[i] - valori[j]) <= soglia:
                conta += 1
    return conta


assert coppie_vicine([24, 30, 27, 21, 28, 26], 2) == 5
assert coppie_vicine([24, 30, 27, 21, 28, 26], 0) == 0
assert coppie_vicine([5, 5, 5], 0) == 3
assert coppie_vicine([], 3) == 0
assert coppie_vicine([7], 3) == 0
print(f"  Coppie vicine: {coppie_vicine([24, 30, 27, 21, 28, 26], 2)}")
print("  Esercizio A1 superato!\n")


# =============================================================================
# Esercizio A2 (in aula): Somme per riga e per colonna
# =============================================================================
print("--- Esercizio A2: Somme per riga e per colonna ---")


def somme_righe(tabella: list[list[int]]) -> list[int]:
    """Una somma per ogni riga."""
    somme: list[int] = []
    for riga in tabella:
        somma: int = 0                 # si azzera a ogni riga
        for valore in riga:
            somma += valore
        somme.append(somma)
    return somme


def somme_colonne(tabella: list[list[int]]) -> list[int]:
    """Una somma per ogni colonna; le righe hanno tutte la stessa lunghezza."""
    somme: list[int] = []
    for c in range(len(tabella[0])):
        somma: int = 0
        for r in range(len(tabella)):
            somma += tabella[r][c]
        somme.append(somma)
    return somme


punti: list[list[int]] = [[28, 30, 25], [24, 27, 29], [30, 26, 22], [21, 25, 27]]
assert somme_righe(punti) == [83, 80, 78, 73]
assert somme_colonne(punti) == [103, 108, 103]
assert somme_righe([[5, 5]]) == [10]
assert somme_colonne([[5, 5]]) == [5, 5]
print(f"  Somme per riga: {somme_righe(punti)}")
print(f"  Somme per colonna: {somme_colonne(punti)}")
print("  Esercizio A2 superato!\n")


# =============================================================================
# Esercizio A3 (in aula): Selection sort
# =============================================================================
print("--- Esercizio A3: Selection sort ---")


def selection_sort(valori: list[float]) -> None:
    """Porta il minimo del resto in posizione i."""
    n: int = len(valori)
    for i in range(n - 1):
        indice_minimo: int = i
        for j in range(i + 1, n):
            if valori[j] < valori[indice_minimo]:
                indice_minimo = j
        valori[i], valori[indice_minimo] = valori[indice_minimo], valori[i]


liste: list[list[float]] = [
    [22, 27, 18, 25, 30],
    [5, 4, 3, 2, 1],
    [1, 2, 3],
    [7, 7, 3, 7, 3],
    [12.5, 11.8, 12.5, 9.9],
    [4],
    [],
]
for lista in liste:
    copia: list[float] = lista.copy()
    selection_sort(copia)
    assert copia == sorted(lista)

voti_a3: list[float] = [22, 27, 18, 25, 30]
selection_sort(voti_a3)
print(f"  Voti ordinati: {voti_a3}")
print("  Esercizio A3 superato!\n")


# =============================================================================
# Esercizio 1: Coppie con lo stesso voto
# Restituire le coppie di posizioni (i, j), i < j, con voti uguali.
# =============================================================================
print("--- Esercizio 1: Coppie con lo stesso voto ---")


def coppie_stesso_voto(voti: list[int]) -> list[tuple[int, int]]:
    """Restituisce le coppie di posizioni (i, j) con i < j e voti[i] == voti[j]."""
    coppie: list[tuple[int, int]] = []
    for i in range(len(voti)):
        for j in range(i + 1, len(voti)):
            if voti[i] == voti[j]:
                coppie.append((i, j))
    return coppie


assert coppie_stesso_voto([24, 30, 24, 27, 30, 24]) == [(0, 2), (0, 5), (1, 4), (2, 5)]
assert coppie_stesso_voto([18, 19, 20]) == []
assert coppie_stesso_voto([]) == []
for i, j in coppie_stesso_voto([24, 30, 24, 27, 30, 24]):
    print(f"  Studenti {i} e {j}: stesso voto")
print("  Esercizio 1 superato!\n")


# =============================================================================
# Esercizio 2: Medie di righe e colonne
# =============================================================================
print("--- Esercizio 2: Medie su una tabella ---")


def medie_righe(tabella: list[list[int]]) -> list[float]:
    """Una media per ogni riga (uno studente)."""
    medie: list[float] = []
    for riga in tabella:
        somma: int = 0
        for valore in riga:
            somma += valore
        medie.append(somma / len(riga))
    return medie


def medie_colonne(tabella: list[list[int]]) -> list[float]:
    """Una media per ogni colonna (un esame); le righe hanno tutte la stessa lunghezza."""
    medie: list[float] = []
    for c in range(len(tabella[0])):
        somma: int = 0
        for r in range(len(tabella)):
            somma += tabella[r][c]
        medie.append(somma / len(tabella))
    return medie


voti: list[list[int]] = [[28, 30, 25], [24, 27, 29], [30, 26, 22]]
assert medie_righe(voti) == [83 / 3, 80 / 3, 78 / 3]
assert medie_colonne(voti) == [82 / 3, 83 / 3, 76 / 3]
assert medie_righe([[18]]) == [18.0]
for r in range(len(voti)):
    print(f"  Studente {r}: media {medie_righe(voti)[r]:.2f}")
for c in range(len(voti[0])):
    print(f"  Esame {c}: media {medie_colonne(voti)[c]:.2f}")
print("  Esercizio 2 superato!\n")


# =============================================================================
# Esercizio 3: Bubble sort con uscita anticipata
# =============================================================================
print("--- Esercizio 3: Bubble sort ---")


def bubble_sort(valori: list[float]) -> None:
    """Scambia le coppie vicine fuori posto; si ferma se una passata non scambia nulla."""
    n: int = len(valori)
    for passata in range(n - 1):
        scambi: bool = False
        for j in range(n - 1 - passata):
            if valori[j] > valori[j + 1]:
                valori[j], valori[j + 1] = valori[j + 1], valori[j]
                scambi = True
        if not scambi:
            break


for lista in liste:
    copia = lista.copy()
    bubble_sort(copia)
    assert copia == sorted(lista)

tempi_gara: list[float] = [12.4, 11.8, 13.1, 11.9, 12.9]
bubble_sort(tempi_gara)
assert tempi_gara == [11.8, 11.9, 12.4, 12.9, 13.1]
print(f"  Tempi ordinati: {tempi_gara}")
print("  Esercizio 3 superato!\n")


# =============================================================================
# Esercizio 4: Coppia più vicina e coppia più lontana
# =============================================================================
print("--- Esercizio 4: Coppia più vicina e più lontana ---")


def coppia_piu_vicina(valori: list[float]) -> tuple[float, float]:
    """Restituisce i due valori, in posizioni diverse, con la differenza minima."""
    migliore: tuple[float, float] = (valori[0], valori[1])
    minima: float = abs(valori[0] - valori[1])
    for i in range(len(valori)):
        for j in range(i + 1, len(valori)):
            differenza: float = abs(valori[i] - valori[j])
            if differenza < minima:
                minima = differenza
                migliore = (valori[i], valori[j])
    return migliore


def coppia_piu_lontana(valori: list[float]) -> tuple[float, float]:
    """Con i cicli: stesso schema, ma si tiene la differenza massima."""
    migliore: tuple[float, float] = (valori[0], valori[1])
    massima: float = abs(valori[0] - valori[1])
    for i in range(len(valori)):
        for j in range(i + 1, len(valori)):
            differenza: float = abs(valori[i] - valori[j])
            if differenza > massima:
                massima = differenza
                migliore = (valori[i], valori[j])
    return migliore


assert coppia_piu_vicina([12.4, 11.8, 13.1, 11.9, 12.9]) == (11.8, 11.9)
assert coppia_piu_vicina([10.0, 10.0, 15.0]) == (10.0, 10.0)
assert coppia_piu_vicina([1.0, 5.0]) == (1.0, 5.0)

altezze: list[float] = [172.0, 181.5, 168.0, 175.5, 180.0]
x, y = coppia_piu_vicina(altezze)
print(f"  Altezze più vicine: {x} e {y} (differenza {abs(x - y):.2f})")

# Senza cicli: la differenza massima è sempre tra il valore minimo e il massimo.
lontani: tuple[float, float] = coppia_piu_lontana(altezze)
assert abs(lontani[0] - lontani[1]) == max(altezze) - min(altezze)
print(f"  Altezze più lontane: {lontani[0]} e {lontani[1]}, cioè min e max della lista")
print("  Esercizio 4 superato!\n")


# =============================================================================
# Esercizio 5: Insertion sort
# =============================================================================
print("--- Esercizio 5: Insertion sort ---")


def insertion_sort(valori: list[float]) -> None:
    """Inserisce ogni valore al suo posto nella parte già ordinata."""
    for i in range(1, len(valori)):
        corrente: float = valori[i]
        j: int = i - 1
        while j >= 0 and valori[j] > corrente:
            valori[j + 1] = valori[j]
            j -= 1
        valori[j + 1] = corrente


for lista in liste:
    copia = lista.copy()
    insertion_sort(copia)
    assert copia == sorted(lista)

punteggi: list[float] = [22, 27, 18, 25, 30]
insertion_sort(punteggi)
assert punteggi == [18, 22, 25, 27, 30]
print(f"  Punteggi ordinati: {punteggi}")
print("  Esercizio 5 superato!\n")


# =============================================================================
# Esercizio 6: Contare i confronti
# =============================================================================
print("--- Esercizio 6: Confronti di selection e insertion sort ---")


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


ordinata: list[float] = [1, 2, 3, 4, 5, 6]
inversa: list[float] = [6, 5, 4, 3, 2, 1]
assert selection_sort_conta(ordinata.copy()) == 15
assert selection_sort_conta(inversa.copy()) == 15           # non dipende dall'ordine
assert insertion_sort_conta(ordinata.copy()) == 5
assert insertion_sort_conta(inversa.copy()) == 15           # dipende dall'ordine
print(f"  Selection: {selection_sort_conta(ordinata.copy())} confronti su ordinata, "
      f"{selection_sort_conta(inversa.copy())} su inversa")
print(f"  Insertion: {insertion_sort_conta(ordinata.copy())} confronti su ordinata, "
      f"{insertion_sort_conta(inversa.copy())} su inversa")
print("  Esercizio 6 superato!\n")


# =============================================================================
# Esercizio 7: Ordine decrescente e classifica
# =============================================================================
print("--- Esercizio 7: Decrescente e classifica ---")


def ordina_decrescente(valori: list[float]) -> None:
    """Bubble sort con il confronto rovesciato."""
    n: int = len(valori)
    for passata in range(n - 1):
        scambi: bool = False
        for j in range(n - 1 - passata):
            if valori[j] < valori[j + 1]:
                valori[j], valori[j + 1] = valori[j + 1], valori[j]
                scambi = True
        if not scambi:
            break


def classifica(studenti: list[tuple[str, float]]) -> None:
    """Ordina sul posto per voto decrescente (campo t[1]) con il selection sort."""
    n: int = len(studenti)
    for i in range(n - 1):
        indice_massimo: int = i
        for j in range(i + 1, n):
            if studenti[j][1] > studenti[indice_massimo][1]:
                indice_massimo = j
        studenti[i], studenti[indice_massimo] = studenti[indice_massimo], studenti[i]


dati: list[float] = [22, 27, 18, 25, 30]
ordina_decrescente(dati)
assert dati == [30, 27, 25, 22, 18]

gruppo: list[tuple[str, float]] = [
    ("Anna", 27.5),
    ("Marco", 22.0),
    ("Luca", 30.0),
    ("Giulia", 24.5),
]
classifica(gruppo)
assert [nome for nome, voto in gruppo] == ["Luca", "Anna", "Giulia", "Marco"]

vuoto: list[tuple[str, float]] = []
classifica(vuoto)
assert vuoto == []

for posizione in range(len(gruppo)):
    nome, voto = gruppo[posizione]
    print(f"  {posizione + 1}. {nome}: {voto:.2f}")
print("  Esercizio 7 superato!\n")


# =============================================================================
# Esercizio 8: Mediana
# =============================================================================
print("--- Esercizio 8: Mediana ---")


def mediana(valori: list[float]) -> float:
    """Ordina una copia con l'insertion sort e restituisce il valore centrale."""
    ordinati: list[float] = valori.copy()
    insertion_sort(ordinati)
    n: int = len(ordinati)
    if n % 2 == 1:
        return ordinati[n // 2]
    return (ordinati[n // 2 - 1] + ordinati[n // 2]) / 2


tempi: list[float] = [12.4, 11.8, 13.1, 11.9, 12.9]
assert mediana(tempi) == 12.4
assert abs(mediana([12.4, 11.8, 13.1, 11.9, 12.9, 12.2]) - 12.3) < 1e-9
assert mediana([7]) == 7
assert tempi == [12.4, 11.8, 13.1, 11.9, 12.9]      # la lista di partenza non cambia
print(f"  Mediana dei tempi: {mediana(tempi):.2f}")
print("  Esercizio 8 superato!\n")


# =============================================================================
# Esercizio 9: Due liste parallele
# =============================================================================
print("--- Esercizio 9: Nomi e voti ordinati insieme ---")


def ordina_due_liste(nomi: list[str], voti: list[float]) -> None:
    """Ordina i voti in modo crescente e sposta i nomi insieme ai voti."""
    for i in range(1, len(voti)):
        voto_corrente: float = voti[i]
        nome_corrente: str = nomi[i]
        j: int = i - 1
        while j >= 0 and voti[j] > voto_corrente:
            voti[j + 1] = voti[j]
            nomi[j + 1] = nomi[j]
            j -= 1
        voti[j + 1] = voto_corrente
        nomi[j + 1] = nome_corrente


nomi_l: list[str] = ["Anna", "Marco", "Luca", "Giulia"]
voti_l: list[float] = [27.5, 22.0, 30.0, 24.5]
ordina_due_liste(nomi_l, voti_l)
assert nomi_l == ["Marco", "Giulia", "Anna", "Luca"]
assert voti_l == [22.0, 24.5, 27.5, 30.0]
for i in range(len(nomi_l)):
    print(f"  {nomi_l[i]}: {voti_l[i]:.2f}")
print("  Esercizio 9 superato!\n")

print("Tutti gli esercizi superati.")
