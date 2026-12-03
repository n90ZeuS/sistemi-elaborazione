# Lezione 15 — Cicli annidati e ordinamento

## Introduzione

Finora un ciclo `for` ha scorso una lista una volta sola: un valore alla volta, dall'inizio alla fine. Molti problemi chiedono qualcosa in più. Per trovare i due studenti con il voto più vicino bisogna confrontare ogni studente con tutti gli altri. Per sommare i voti di una tabella bisogna scorrere le righe e, dentro ogni riga, le colonne. In questi casi serve un ciclo dentro un altro ciclo: i **cicli annidati**.

Questa lezione ha due parti.

**Prima parte: i cicli annidati.**

- un ciclo dentro un altro, seguito passo dopo passo, e quante volte gira il corpo;
- le **coppie** di elementi, con e senza ripetizioni;
- le **tabelle** come liste di liste, con somme per riga e per colonna;
- come **leggere** un ciclo annidato e gli errori più frequenti.

**Seconda parte: gli algoritmi di ordinamento.** Ordinare i dati serve continuamente: per trovare la mediana, per fare una classifica, per individuare i valori più alti. Python ha già `sorted()` e `.sort()`, che in pratica userete sempre. Qui scriviamo a mano tre algoritmi: **selection sort**, **bubble sort** e **insertion sort**. Servono a capire che cosa succede dentro `sorted()` e ad allenarsi sui cicli annidati: ogni algoritmo è un ciclo dentro un ciclo, con una piccola idea diversa.

In fondo alla dispensa c'è una sezione **Per approfondire** con argomenti che a lezione non c'è tempo di spiegare (il rango, i duplicati, la contingenza, le finestre, la stabilità, la mediana). Sono in programma e si studiano da soli.

Il giorno dopo questa lezione (10/12) c'è il laboratorio L05 sulle classi; il laboratorio L06 (17/12) è dedicato a cicli annidati e ordinamento.

---

## Un ciclo dentro un altro

Il corpo di un ciclo può contenere un altro ciclo. Per ogni giro del ciclo **esterno**, il ciclo **interno** viene eseguito per intero, dall'inizio alla fine:

```python
nomi: list[str] = ["Anna", "Marco", "Luca"]
esami: list[str] = ["Statistica", "Informatica"]

for nome in nomi:
    for esame in esami:
        print(f"{nome} - {esame}")
```

Output:

```text
Anna - Statistica
Anna - Informatica
Marco - Statistica
Marco - Informatica
Luca - Statistica
Luca - Informatica
```

Il ciclo esterno sceglie `"Anna"`. Il ciclo interno scorre tutti gli esami. Poi il ciclo esterno passa a `"Marco"` e il ciclo interno riparte da capo. Le stampe escono nell'ordine che si vede sopra: la variabile del ciclo interno cambia più in fretta di quella del ciclo esterno.

È come l'orologio: i minuti fanno un giro completo per ogni ora che passa.

---

## Seguire un ciclo annidato passo dopo passo

Il modo più sicuro per capire un ciclo annidato è seguirlo a mano, scrivendo i valori delle variabili a ogni giro. Prendiamo due cicli piccoli:

```python
for i in range(3):
    for j in range(2):
        print(f"i = {i}, j = {j}")
```

Output:

```text
i = 0, j = 0
i = 0, j = 1
i = 1, j = 0
i = 1, j = 1
i = 2, j = 0
i = 2, j = 1
```

Ecco la stessa esecuzione, un giro del corpo per riga:

| `i` | `j` | Che cosa stampa |
|---|---|---|
| 0 | 0 | `i = 0, j = 0` |
| 0 | 1 | `i = 0, j = 1` |
| 1 | 0 | `i = 1, j = 0` |
| 1 | 1 | `i = 1, j = 1` |
| 2 | 0 | `i = 2, j = 0` |
| 2 | 1 | `i = 2, j = 1` |
Si legge così: `i` resta fermo a 0 mentre `j` passa da 0 a 1; poi `i` sale a 1 e `j` riparte da 0; e così via. Le righe sono 6 perché il ciclo esterno fa 3 giri e l'interno ne fa 2 per ogni giro esterno. Quando un ciclo annidato non torna, conviene sempre fare una tabella come questa su una lista di due o tre elementi.

---

## Quante volte gira il corpo

Per capire quanto lavoro fa un ciclo annidato basta contare quante volte viene eseguita l'istruzione più interna. Se il ciclo esterno fa `n` giri e l'interno ne fa `m` per ogni giro esterno, il corpo gira `n · m` volte:

```python
giri: int = 0
for nome in nomi:
    for esame in esami:
        giri += 1

print(giri)    # 6 = 3 * 2
```

| Esterno | Interno | Giri del corpo |
|---|---|---|
| 3 nomi | 2 esami | 3 · 2 = 6 |
| 30 studenti | 10 esami | 30 · 10 = 300 |
| 100 studenti | 100 studenti | 100 · 100 = 10 000 |

Con due cicli sulla stessa lista di `n` elementi i giri sono `n · n`. Raddoppiare la lista vuol dire quadruplicare il lavoro. Con poche decine di valori non si nota; con centinaia di migliaia sì. Per questo conviene sempre chiedersi quante volte gira il corpo prima di scrivere il ciclo.

---

## Tutte le coppie (i, j)

Per esaminare ogni coppia di elementi di una lista si usano due indici, uno per ciclo:

```python
voti: list[int] = [24, 30, 27, 21]

for i in range(len(voti)):
    for j in range(len(voti)):
        print(f"({i}, {j})")      # 4 * 4 = 16 coppie
```

Con 4 voti il corpo gira `4 · 4 = 16` volte. Le coppie sono nella tabella qui sotto: una riga per `i`, una colonna per `j`.

| | `j = 0` | `j = 1` | `j = 2` | `j = 3` |
|---|---|---|---|---|
| **`i = 0`** | (0, 0) | (0, 1) | (0, 2) | (0, 3) |
| **`i = 1`** | (1, 0) | (1, 1) | (1, 2) | (1, 3) |
| **`i = 2`** | (2, 0) | (2, 1) | (2, 2) | (2, 3) |
| **`i = 3`** | (3, 0) | (3, 1) | (3, 2) | (3, 3) |

Ci sono due difetti:

- sulla diagonale `i == j` si confronta un elemento con **sé stesso**;
- le coppie fuori diagonale si ripetono: `(0, 1)` e `(1, 0)` contengono gli stessi due studenti.

Se vogliamo confrontare due liste diverse, come nomi ed esami, tutte le coppie vanno bene: ogni combinazione è una coppia diversa. Il problema nasce quando la lista è la stessa.

---

## Coppie senza ripetizioni: j parte da i + 1

Per guardare ogni coppia una volta sola, il ciclo interno parte dall'elemento **dopo** quello esterno:

```python
voti: list[int] = [24, 30, 27, 21]

for i in range(len(voti)):
    for j in range(i + 1, len(voti)):
        print(f"({i}, {j}): {voti[i]} e {voti[j]}")
```

Output:

```text
(0, 1): 24 e 30
(0, 2): 24 e 27
(0, 3): 24 e 21
(1, 2): 30 e 27
(1, 3): 30 e 21
(2, 3): 27 e 21
```

Nella tabella di prima sono le coppie sopra la diagonale: `(0, 1)`, `(0, 2)`, `(0, 3)`, `(1, 2)`, `(1, 3)`, `(2, 3)`. Quelle sotto sono coppie già viste, quelle sulla diagonale sono elementi confrontati con sé stessi.

| Elementi `n` | Coppie distinte `n · (n − 1) / 2` |
|---|---|
| 4 | 6 |
| 5 | 10 |
| 10 | 45 |
| 30 | 435 |
| 100 | 4 950 |

Il conto: il primo elemento ha `n − 1` compagni, il secondo `n − 2`, e così via fino a 0. La somma è `n · (n − 1) / 2`.

---

## Esempio svolto: contare le coppie con voti vicini

Quante coppie di studenti hanno voti che differiscono al massimo di 2 punti? Si guardano tutte le coppie una volta sola e si conta quelle che passano la condizione. È lo schema «conta quanti» con due cicli:

```python
voti: list[int] = [24, 30, 27, 21, 28, 26]

vicine: int = 0
for i in range(len(voti)):
    for j in range(i + 1, len(voti)):
        if abs(voti[i] - voti[j]) <= 2:
            print(f"{voti[i]} e {voti[j]}")
            vicine += 1

print(f"Coppie con voti vicini: {vicine}")
```

Output:

```text
24 e 26
30 e 28
27 e 28
27 e 26
28 e 26
Coppie con voti vicini: 5
```

I voti sono `[24, 30, 27, 21, 28, 26]`. Seguiamo i giri del ciclo esterno:

| `i` | `voti[i]` | Compagni `j > i` che passano il filtro |
|---|---|---|
| 0 | 24 | 26 (differenza 2) |
| 1 | 30 | 28 (differenza 2) |
| 2 | 27 | 28 (differenza 1), 26 (differenza 1) |
| 3 | 21 | nessuno |
| 4 | 28 | 26 (differenza 2) |
| 5 | 26 | nessun compagno dopo di lui |

Sono 5 coppie. Le 15 coppie possibili (6 · 5 / 2) sono state controllate una volta sola. Cambiando la condizione nell'`if` si risolvono molti problemi simili: coppie con lo stesso voto, coppie con somma uguale a un valore, coppie in cui uno è il doppio dell'altro.

---

## Esempio: la coppia più vicina

Dati i tempi di cinque corridori, quali due sono più vicini? Bisogna guardare tutte le coppie e tenere quella con la differenza minore. È lo schema «cerca il minimo», applicato alle coppie:

```python
def coppia_piu_vicina(valori: list[float]) -> tuple[float, float]:
    migliore: tuple[float, float] = (valori[0], valori[1])
    minima: float = abs(valori[0] - valori[1])
    for i in range(len(valori)):
        for j in range(i + 1, len(valori)):
            differenza: float = abs(valori[i] - valori[j])
            if differenza < minima:
                minima = differenza
                migliore = (valori[i], valori[j])
    return migliore
```

```python
tempi: list[float] = [12.4, 11.8, 13.1, 11.9, 12.9]
print(coppia_piu_vicina(tempi))    # (11.8, 11.9)
```

Il valore iniziale della differenza minima è quello della prima coppia: così il confronto parte da un valore reale. Il ciclo interno parte da `i + 1` perché `abs(a - b)` è uguale a `abs(b - a)` e non serve controllare due volte.


---

## Tabelle: liste di liste

Una tabella, come i voti di quattro studenti in tre esami, si rappresenta con una **lista di liste**: ogni elemento della lista esterna è una riga.

```python
tabella: list[list[int]] = [
    [28, 30, 25],
    [24, 27, 29],
    [30, 26, 22],
    [21, 25, 27],
]

print(tabella[0][2])     # 25: riga 0, colonna 2
print(tabella[2][0])     # 30: riga 2, colonna 0
righe: int = len(tabella)        # 4
colonne: int = len(tabella[0])   # 3
```

| | `c = 0` | `c = 1` | `c = 2` |
|---|---|---|---|
| **`r = 0`** | 28 | 30 | 25 |
| **`r = 1`** | 24 | 27 | 29 |
| **`r = 2`** | 30 | 26 | 22 |
| **`r = 3`** | 21 | 25 | 27 |

Le righe sono gli studenti, le colonne gli esami.

`tabella[r][c]` si legge da sinistra a destra: `tabella[r]` è la riga `r` (una lista), e `[c]` prende il valore in colonna `c`. Prima la riga, poi la colonna.

---

## Scorrere una tabella: somma per riga e per colonna

Per **ogni riga** si somma sulle colonne:

```python
somme_righe: list[int] = []
for r in range(righe):
    somma: int = 0
    for c in range(colonne):
        somma += tabella[r][c]
    somme_righe.append(somma)

print(somme_righe)    # [83, 80, 78, 73]
```

Per **ogni colonna** si somma sulle righe. È lo stesso schema, ma i due cicli si scambiano:

```python
somme_colonne: list[int] = []
for c in range(colonne):
    somma: int = 0
    for r in range(righe):
        somma += tabella[r][c]
    somme_colonne.append(somma)

print(somme_colonne)  # [103, 108, 103]
```

| | `c = 0` | `c = 1` | `c = 2` | Somma riga |
|---|---|---|---|---|
| **`r = 0`** | 28 | 30 | 25 | **83** |
| **`r = 1`** | 24 | 27 | 29 | **80** |
| **`r = 2`** | 30 | 26 | 22 | **78** |
| **`r = 3`** | 21 | 25 | 27 | **73** |
| **Somma colonna** | **103** | **108** | **103** | |

Il trucco è chiedersi che cosa deve restare fermo mentre l'altro indice scorre. Nella somma per riga resta ferma `r`, nella somma per colonna resta ferma `c`. Per una media: una riga ha `colonne` valori, una colonna ha `righe` valori. Quindi:

```python
for c in range(colonne):
    print(f"Media dell'esame {c}: {somme_colonne[c] / righe:.2f}")
for r in range(righe):
    print(f"Media dello studente {r}: {somme_righe[r] / colonne:.2f}")
```

Output:

```text
Media dell'esame 0: 25.75
Media dell'esame 1: 27.00
Media dell'esame 2: 25.75
Media dello studente 0: 27.67
Media dello studente 1: 26.67
Media dello studente 2: 26.00
Media dello studente 3: 24.33
```

Se non servono gli indici, si può scorrere i valori direttamente:

```python
totale: int = 0
for riga in tabella:
    for voto in riga:
        totale += voto

print(totale)    # 314
```

---

## Il massimo di una tabella

Per trovare il massimo si controllano tutte le celle. Se serve anche la posizione, si ricordano riga e colonna:

```python
massimo: int = tabella[0][0]
riga_max: int = 0
colonna_max: int = 0
for r in range(righe):
    for c in range(colonne):
        if tabella[r][c] > massimo:
            massimo = tabella[r][c]
            riga_max = r
            colonna_max = c

print(f"{massimo} in riga {riga_max}, colonna {colonna_max}")
```

Output:

```text
30 in riga 0, colonna 1
```

Il confronto è `>` e non `>=`: se il massimo compare più volte, resta la prima posizione trovata. Qui il 30 compare due volte (riga 0 colonna 1, riga 2 colonna 0) e il risultato è la prima.

---

## Come leggere un ciclo annidato

Davanti a un ciclo annidato, tre domande:

1. **Quanti giri fa il ciclo esterno?** Ad esempio `n`.
2. **Quanti giri fa l'interno per ogni giro esterno?** Sempre `m`, oppure un numero che dipende da `i`.
3. **Quanto vale il totale?** `n · m` se l'interno ha sempre `m` giri, la somma dei giri se cambiano.

| Cicli | Giri del corpo |
|---|---|
| `for i in range(n)` / `for j in range(m)` | `n · m` |
| `for i in range(n)` / `for j in range(n)` | `n · n` |
| `for i in range(n)` / `for j in range(i + 1, n)` | `n · (n − 1) / 2` |

E una quarta, per scrivere il ciclo giusto: **che cosa resta fermo mentre l'altro indice scorre?** Nelle coppie resta fermo `i`, nelle somme per riga resta ferma `r`.

---

## Errori frequenti

Tre errori da riconoscere.

```python
# SBAGLIATO: la i interna sovrascrive quella esterna
for i in range(3):
    for i in range(3):
        print(i)

# GIUSTO: due nomi diversi
for i in range(3):
    for j in range(3):
        print(i, j)
```

Il primo errore è usare lo stesso nome per i due contatori: la `i` interna sovrascrive quella esterna.

```python
# j parte da 0: ogni coppia compare due volte, e c'è anche (i, i)
for i in range(len(voti)):
    for j in range(len(voti)):
        ...

# j parte da i + 1: ogni coppia compare una volta
for i in range(len(voti)):
    for j in range(i + 1, len(voti)):
        ...
```

Il secondo è partire da 0 quando si vogliono coppie senza ripetizioni.

Il terzo è azzerare l'accumulatore nel posto sbagliato. Se la somma si azzera una volta sola, fuori dai cicli, ogni riga somma anche quelle precedenti:

```python
# SBAGLIATO: somma azzerata una volta sola, fuori dai cicli
somme: list[int] = []
somma: int = 0
for riga in tabella:
    for voto in riga:
        somma += voto
    somme.append(somma)
print(somme)    # [83, 163, 241, 314]
```

Output:

```text
[83, 163, 241, 314]
```

```python
# GIUSTO: somma azzerata a ogni giro del ciclo esterno
somme: list[int] = []
for riga in tabella:
    somma: int = 0
    for voto in riga:
        somma += voto
    somme.append(somma)
print(somme)    # [83, 80, 78, 73]
```

Output:

```text
[83, 80, 78, 73]
```

Regola: una variabile che raccoglie un risultato **per ogni giro esterno** va creata e azzerata **dentro** il ciclo esterno, prima di quello interno.

---

## Dai cicli annidati all'ordinamento

Gli algoritmi di ordinamento sono tutti cicli annidati: un ciclo esterno e un ciclo interno, con una diversa idea per l'interno.

| Algoritmo | Ciclo esterno | Ciclo interno |
|---|---|---|
| Selection sort | sceglie la posizione `i` da sistemare | cerca il minimo tra le posizioni da `i` in poi |
| Bubble sort | ripete le passate | confronta e scambia i vicini |
| Insertion sort | prende il prossimo valore | lo sposta indietro fino al suo posto |

I tre algoritmi hanno la stessa forma:

- prendono una lista di numeri;
- la **modificano sul posto**: non restituiscono nulla, il tipo di ritorno è `None`;
- sono fatti da due cicli annidati.

Usiamo la stessa lista in tutti gli esempi: `[22, 27, 18, 25, 30]`, cinque voti da ordinare dal più basso al più alto. Una funzione che ordina sul posto restituisce `None`: scrivere `voti = selection_sort(voti)` non ordina niente e lascia `voti` uguale a `None`.

---

## Scambiare due elementi

Tutti gli ordinamenti scambiano due elementi di posto. In Python si usa l'unpacking, senza variabile d'appoggio:

```python
voti: list[int] = [22, 27, 18]
voti[0], voti[2] = voti[2], voti[0]
print(voti)    # [18, 27, 22]
```

Output:

```text
[18, 27, 22]
```

L'errore tipico è scrivere due assegnazioni di seguito:

```python
voti: list[int] = [22, 27, 18]
voti[0] = voti[2]
voti[2] = voti[0]
print(voti)    # [18, 27, 18]: il 22 è perso
```

Output:

```text
[18, 27, 18]
```

Dopo la prima assegnazione il 22 è stato cancellato: la seconda riga copia di nuovo il valore già copiato. L'assegnazione con virgola prima legge **entrambi** i valori a destra e poi li scrive.

---

## Selection sort

**Idea.** Si cerca il valore più piccolo di tutta la lista e lo si porta in posizione 0. Poi si cerca il più piccolo del resto e lo si porta in posizione 1. E così via. A ogni giro cresce di uno la parte iniziale, già in ordine e già definitiva.

```python
def selection_sort(valori: list[float]) -> None:
    n: int = len(valori)
    for i in range(n - 1):
        indice_minimo: int = i
        for j in range(i + 1, n):
            if valori[j] < valori[indice_minimo]:
                indice_minimo = j
        valori[i], valori[indice_minimo] = valori[indice_minimo], valori[i]
```

Nel ciclo interno, `indice_minimo` ricorda dove si trova il valore più piccolo trovato finora tra le posizioni `i` e la fine. Alla fine del ciclo interno si fa **un solo scambio**.

Il ciclo esterno fa `n − 1` giri: quando restano due soli valori e il minore è a posto, l'ultimo è già al suo posto. Il ciclo interno confronta `n − 1 − i` valori, quindi in totale `n · (n − 1) / 2` confronti, qualunque sia la lista.

Esecuzione su `[22, 27, 18, 25, 30]`:

| Passo | Lista | Cosa succede |
|---|---|---|
| 0 | `[22, 27, 18, 25, 30]` | Lista di partenza |
| 1 | `[18, 27, 22, 25, 30]` | i=0: minimo 18 in posizione 2, scambio |
| 2 | `[18, 22, 27, 25, 30]` | i=1: minimo 22 in posizione 2, scambio |
| 3 | `[18, 22, 25, 27, 30]` | i=2: minimo 25 in posizione 3, scambio |
| 4 | `[18, 22, 25, 27, 30]` | i=3: minimo 27 già a posto |

**Il primo giro nel dettaglio** (`i = 0`). Il ciclo interno scorre le posizioni da 1 a 4 e tiene la posizione del minimo; alla fine si scambia:

```python
valori: list[float] = [22, 27, 18, 25, 30]
i: int = 0
indice_minimo: int = i
for j in range(i + 1, len(valori)):
    if valori[j] < valori[indice_minimo]:
        indice_minimo = j
    print(f"j = {j}: valori[j] = {valori[j]}, indice_minimo = {indice_minimo}")
valori[i], valori[indice_minimo] = valori[indice_minimo], valori[i]
print(valori)
```

Output:

```text
j = 1: valori[j] = 27, indice_minimo = 0
j = 2: valori[j] = 18, indice_minimo = 2
j = 3: valori[j] = 25, indice_minimo = 2
j = 4: valori[j] = 30, indice_minimo = 2
[18, 27, 22, 25, 30]
```

`indice_minimo` parte da 0 (il valore 22), passa a 2 quando incontra il 18 e non cambia più. Poi si scambiano le posizioni 0 e 2.

---

## Bubble sort

**Idea.** Si scorre la lista confrontando le coppie di vicini: se sono nell'ordine sbagliato, si scambiano. Dopo una passata il valore più grande è arrivato in fondo, come una bolla che sale. Si ripete sulla parte che resta.

```python
def bubble_sort(valori: list[float]) -> None:
    n: int = len(valori)
    for passata in range(n - 1):
        scambi: bool = False
        for j in range(n - 1 - passata):
            if valori[j] > valori[j + 1]:
                valori[j], valori[j + 1] = valori[j + 1], valori[j]
                scambi = True
        if not scambi:
            break
```

Il ciclo interno confronta `valori[j]` e `valori[j + 1]`, e si accorcia a ogni passata (`n - 1 - passata`) perché la coda è già a posto. La variabile `scambi` permette l'**uscita anticipata**: se una passata intera non ha scambiato nulla, la lista è ordinata e si esce con `break`. Su una lista già ordinata basta una passata.

Esecuzione su `[22, 27, 18, 25, 30]`:

| Passo | Lista | Cosa succede |
|---|---|---|
| 0 | `[22, 27, 18, 25, 30]` | Lista di partenza |
| 1 | `[22, 18, 25, 27, 30]` | passata 1: 2 scambi |
| 2 | `[18, 22, 25, 27, 30]` | passata 2: 1 scambio |
| 3 | `[18, 22, 25, 27, 30]` | passata 3: nessuno scambio, fine |

L'ultima passata non scambia nulla: la terza di quattro possibili. L'uscita anticipata ha risparmiato un giro.

**La prima passata nel dettaglio.** Si confrontano i vicini da sinistra a destra:

```python
valori: list[float] = [22, 27, 18, 25, 30]
for j in range(len(valori) - 1):
    a: float = valori[j]
    c: float = valori[j + 1]
    if a > c:
        valori[j], valori[j + 1] = c, a
        esito: str = "scambio"
    else:
        esito = "a posto"
    print(f"j = {j}: {a} e {c}, {esito}: {valori}")
```

Output:

```text
j = 0: 22 e 27, a posto: [22, 27, 18, 25, 30]
j = 1: 27 e 18, scambio: [22, 18, 27, 25, 30]
j = 2: 27 e 25, scambio: [22, 18, 25, 27, 30]
j = 3: 27 e 30, a posto: [22, 18, 25, 27, 30]
```

Il 22 e il 27 sono già nell'ordine giusto. Il 27 viene scambiato prima con il 18 e poi con il 25, e si ferma davanti al 30. Al termine della passata ci sono due scambi, come nella tabella di prima, e il valore più grande è in fondo.

---

## Insertion sort

**Idea.** È il modo in cui si ordinano le carte in mano. Si tiene una parte iniziale già ordinata. Si prende il valore successivo e lo si fa scorrere all'indietro fino al suo posto, spostando a destra i valori più grandi.

```python
def insertion_sort(valori: list[float]) -> None:
    for i in range(1, len(valori)):
        corrente: float = valori[i]
        j: int = i - 1
        while j >= 0 and valori[j] > corrente:
            valori[j + 1] = valori[j]
            j -= 1
        valori[j + 1] = corrente
```

Il ciclo esterno prende `corrente = valori[i]`. Il `while` sposta a destra i valori più grandi di `corrente`, finché trova un valore più piccolo oppure arriva all'inizio (`j >= 0`). Poi `corrente` viene scritto nel buco rimasto. Qui il ciclo interno è un `while` perché non si sa in anticipo quanti spostamenti servono.

Esecuzione su `[22, 27, 18, 25, 30]`:

| Passo | Lista | Cosa succede |
|---|---|---|
| 0 | `[22, 27, 18, 25, 30]` | Lista di partenza |
| 1 | `[22, 27, 18, 25, 30]` | i=1: 27 resta dov'è |
| 2 | `[18, 22, 27, 25, 30]` | i=2: inserisco 18 in posizione 0 |
| 3 | `[18, 22, 25, 27, 30]` | i=3: inserisco 25 in posizione 2 |
| 4 | `[18, 22, 25, 27, 30]` | i=4: 30 resta dov'è |

Se la lista è già ordinata, il `while` non entra mai e si fa un solo confronto per elemento.

**Il giro `i = 2` nel dettaglio** (si inserisce il 18 nella parte ordinata `[22, 27]`):

```python
valori: list[float] = [22, 27, 18, 25, 30]
i: int = 2
corrente: float = valori[i]
j: int = i - 1
while j >= 0 and valori[j] > corrente:
    valori[j + 1] = valori[j]
    j -= 1
    print(f"sposto a destra: {valori}")
valori[j + 1] = corrente
print(f"inserisco {corrente} in posizione {j + 1}: {valori}")
```

Output:

```text
sposto a destra: [22, 27, 27, 25, 30]
sposto a destra: [22, 22, 27, 25, 30]
inserisco 18 in posizione 0: [18, 22, 27, 25, 30]
```

Il 27 e poi il 22 vengono spostati a destra. Quando `j` arriva a -1 il `while` si ferma e il 18 viene scritto in posizione 0, nel buco rimasto.

---

## Quanti confronti?

Quale algoritmo fa meno lavoro? Si può misurare **contando i confronti**. Basta aggiungere un contatore e restituirlo:

```python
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
```

Proviamoli su tre liste di sei elementi:

```python
prove: list[list[float]] = [[1, 2, 3, 4, 5, 6], [6, 5, 4, 3, 2, 1], [3, 6, 1, 5, 2, 4]]
nomi_prove: list[str] = ["già ordinata", "inversa", "mescolata"]
for k in range(len(prove)):
    s: int = selection_sort_conta(prove[k].copy())
    bb: int = bubble_sort_conta(prove[k].copy())
    ins: int = insertion_sort_conta(prove[k].copy())
    print(f"{nomi_prove[k]}: selection {s}, bubble {bb}, insertion {ins}")
```

Output:

```text
già ordinata: selection 15, bubble 5, insertion 5
inversa: selection 15, bubble 15, insertion 15
mescolata: selection 15, bubble 14, insertion 12
```

Si leggono tre cose:

- il **selection sort** fa sempre lo stesso numero di confronti (15 con 6 elementi, `6 · 5 / 2`), anche se la lista è già ordinata;
- il **bubble sort** su una lista già ordinata fa una sola passata (5 confronti) grazie all'uscita anticipata;
- l'**insertion sort** su una lista già ordinata fa un solo confronto per elemento; su una lista inversa deve spostare tutto, ed è il caso in cui lavora di più.

Non esiste un algoritmo sempre migliore: dipende dall'ordine iniziale dei dati.

---

## Confronto con sorted() e .sort()

I tre algoritmi danno lo stesso risultato di Python:

```python
dati: list[float] = [22, 27, 18, 25, 30]
selection_sort(dati)
print(dati)                              # [18, 22, 25, 27, 30]
print(dati == sorted([22, 27, 18, 25, 30]))    # True
```

Tre differenze da ricordare:

| | Tipo | Cosa fa |
|---|---|---|
| `selection_sort(lista)` e gli altri due | `None` | modifica la lista sul posto |
| `lista.sort()` | `None` | modifica la lista sul posto |
| `sorted(lista)` | nuova lista | l'originale resta com'è |

```python
originale: list[float] = [22, 27, 18, 25, 30]

nuova: list[float] = sorted(originale)   # nuova lista
print(originale)      # [22, 27, 18, 25, 30]  non cambia
print(nuova)          # [18, 22, 25, 27, 30]

originale.sort()                         # ordina sul posto
print(originale)      # [18, 22, 25, 27, 30]
```

| Algoritmo | Idea in una frase | Confronti |
|---|---|---|
| Selection | porta il minimo del resto in posizione `i` | sempre `n · (n − 1) / 2` |
| Bubble | scambia i vicini fuori posto | di meno se si esce presto |
| Insertion | inserisce ogni valore nella parte ordinata | di meno se la lista è quasi ordinata |

In pratica si usa sempre quello di Python: è scritto molto meglio ed è molto più veloce sulle liste grandi.

---

## Ordine decrescente

Per ordinare dal più grande al più piccolo non serve un altro algoritmo: si cambia il confronto. Nel selection sort si cerca il massimo invece del minimo:

```python
def selection_sort_decrescente(valori: list[float]) -> None:
    n: int = len(valori)
    for i in range(n - 1):
        indice_massimo: int = i
        for j in range(i + 1, n):
            if valori[j] > valori[indice_massimo]:     # prima era <
                indice_massimo = j
        valori[i], valori[indice_massimo] = valori[indice_massimo], valori[i]

dati: list[float] = [22, 27, 18, 25, 30]
selection_sort_decrescente(dati)
print(dati)    # [30, 27, 25, 22, 18]
```

Output:

```text
[30, 27, 25, 22, 18]
```

Negli altri due algoritmi basta rovesciare `>` in `<`. Conviene cambiare anche il nome della variabile (`indice_massimo`), altrimenti chi legge si confonde.

---

## Ordinare tuple per un campo

Le stesse idee valgono se gli elementi sono tuple `(nome, voto)`: si confronta il campo che interessa, qui `t[1]`, e si spostano le tuple intere.

```python
def insertion_sort_per_voto(studenti: list[tuple[str, float]]) -> None:
    for i in range(1, len(studenti)):
        corrente: tuple[str, float] = studenti[i]
        j: int = i - 1
        while j >= 0 and studenti[j][1] > corrente[1]:
            studenti[j + 1] = studenti[j]
            j -= 1
        studenti[j + 1] = corrente

classe: list[tuple[str, float]] = [("Anna", 27.5), ("Marco", 22.0),
                                   ("Luca", 30.0), ("Giulia", 24.5)]
insertion_sort_per_voto(classe)
print(classe)
# [('Marco', 22.0), ('Giulia', 24.5), ('Anna', 27.5), ('Luca', 30.0)]
```

Il confronto è `studenti[j][1] > corrente[1]`: prima si prende la tupla in posizione `j`, poi il suo campo 1 (il voto). Le tuple si muovono intere, quindi nome e voto restano insieme. Per usare un altro campo basta cambiare l'indice nel confronto.

---

## Riepilogo

- Un ciclo annidato fa girare il ciclo interno per intero a ogni giro dell'esterno: il corpo gira `n · m` volte.
- Per seguirlo basta una tabella con i valori di `i` e `j` a ogni giro.
- **Coppie senza ripetizioni**: `j` parte da `i + 1`, e le coppie sono `n · (n − 1) / 2`.
- **Tabelle**: `tabella[r][c]`, prima la riga e poi la colonna. Somma per riga e per colonna cambiando i ruoli dei cicli.
- Un accumulatore per ogni giro esterno va azzerato dentro il ciclo esterno.
- Un algoritmo di ordinamento è un **ciclo dentro un ciclo**, con una diversa idea per il ciclo interno.
- **Selection sort**: cerca il minimo del resto e lo porta in posizione `i`; un solo scambio per giro.
- **Bubble sort**: scambia i vicini fuori posto; si ferma se una passata non scambia nulla.
- **Insertion sort**: inserisce ogni valore nella parte già ordinata, spostando a destra i più grandi.
- I tre algoritmi **modificano la lista sul posto** e restituiscono `None`; `sorted()` restituisce una nuova lista.
- Per l'ordine decrescente o per le tuple si cambia solo il **confronto**.
- In pratica si usano `sorted()` e `.sort()`.

---

## Domande di verifica

1. **Quante volte gira il corpo di due cicli annidati con `range(5)` e `range(8)`?** E con `range(10)` e `range(i + 1, 10)` per `i` da 0 a 9?

2. **Perché nel ciclo delle coppie si scrive `range(i + 1, n)` e non `range(n)`?** Cosa cambia nel risultato?

3. **In `tabella[2][1]` quale indice è la riga e quale la colonna?** Cosa vale se la tabella ha tre righe e due colonne?

4. **Qual è la differenza tra scorrere una tabella per riga e per colonna?** Quale indice resta fermo in ciascun caso?

5. **In una somma per riga, dove va scritto `somma = 0`?** Cosa si ottiene scrivendolo prima di entrambi i cicli?

6. **Perché una funzione che ordina sul posto restituisce `None`?** Cosa succede se scrivete `voti = selection_sort(voti)`?

7. **Perché lo scambio `a[i], a[j] = a[j], a[i]` funziona, mentre due assegnazioni di seguito no?**

8. **Nel selection sort quanti scambi si fanno al massimo?** Quanti confronti fa con 8 elementi?

9. **Nel bubble sort, a cosa serve la variabile `scambi`?** Quante passate fa su una lista già ordinata?

10. **Nell'insertion sort, perché il ciclo interno è un `while` e non un `for`?** Cosa succede se si toglie la condizione `j >= 0`?

11. **Come si modifica `insertion_sort` per ordinare in modo decrescente?** E per ordinare una lista di tuple `(nome, età)` per età?

12. **Perché in pratica si usa `sorted()` anche se sapete scrivere i tre algoritmi?**

---

## Esercizi in aula

Da fare insieme, in classe. Le soluzioni sono in `codice/T15_cicli_annidati_ordinamento/esercizi.py` (esercizi A1-A3).

**A1.** Scrivete `coppie_vicine(valori: list[int], soglia: int) -> int` che conta le coppie di posizioni diverse (ciascuna una volta) con differenza assoluta minore o uguale a `soglia`. Provate con `[24, 30, 27, 21, 28, 26]` e soglia 2: il risultato è 5.

**A2.** Scrivete `somme_righe(tabella: list[list[int]]) -> list[int]` e `somme_colonne(tabella: list[list[int]]) -> list[int]`. Provate con la tabella dei voti della lezione: `[83, 80, 78, 73]` per le righe e `[103, 108, 103]` per le colonne.

**A3.** Scrivete `selection_sort(valori: list[float]) -> None` e verificatelo con `assert` su alcune liste (vuota, un elemento, già ordinata, inversa, con ripetizioni): il risultato deve essere uguale a quello di `sorted()`.

---

## Esercizi

### Base

1. Data una lista di voti, scrivete `coppie_stesso_voto(voti: list[int]) -> list[tuple[int, int]]` che restituisce le coppie di **posizioni** `(i, j)`, con `i < j`, di studenti con lo stesso voto. Ogni coppia va elencata una volta sola.

2. Data la tabella `[[28, 30, 25], [24, 27, 29], [30, 26, 22]]` (righe = studenti, colonne = esami), scrivete `medie_righe` e `medie_colonne`: la media di ogni studente e la media di ogni esame.

3. Scrivete `bubble_sort(valori: list[float]) -> None` con uscita anticipata e verificatelo sulle stesse liste dell'esercizio A3.

### Intermedio

4. Scrivete `coppia_piu_vicina(valori: list[float]) -> tuple[float, float]`. Poi modificatela per trovare la coppia con la differenza **massima**: cosa potete dire senza fare i cicli?

5. Scrivete `insertion_sort(valori: list[float]) -> None` e verificatelo sulle stesse liste.

6. Contate i confronti fatti da selection sort e insertion sort su `[1, 2, 3, 4, 5, 6]` e su `[6, 5, 4, 3, 2, 1]`. Quale dei due algoritmi dipende dall'ordine iniziale?

### Avanzato

7. Scrivete `ordina_decrescente(valori: list[float]) -> None` con il bubble sort. Poi scrivete `classifica(studenti: list[tuple[str, float]]) -> None` che ordina per voto decrescente con il selection sort.

8. Scrivete `mediana(valori: list[float]) -> float` che ordina una **copia** con uno dei tre algoritmi e restituisce il valore centrale (la media dei due centrali se i valori sono un numero pari). La lista di partenza non deve cambiare.

9. Scrivete `ordina_due_liste(nomi: list[str], voti: list[float]) -> None` che ordina i `voti` in modo crescente con l'insertion sort e sposta allo stesso modo i `nomi`, così che ogni nome resti accanto al suo voto.

Le soluzioni degli esercizi 1-9 e di quelli in aula sono in `codice/T15_cicli_annidati_ordinamento/esercizi.py`.

---

## Osservazioni finali

Un ciclo annidato non è più difficile di un ciclo semplice: il ciclo interno fa un giro completo a ogni passo del ciclo esterno. Per leggerlo basta chiedersi quanti giri fa ciascuno e che cosa resta fermo mentre l'altro scorre. Se un ciclo annidato non fa quello che vi aspettate, fate la tabella dei valori di `i` e `j` su una lista di tre elementi: quasi sempre l'errore si vede subito.

I tre algoritmi di ordinamento sono tre modi diversi di usare due cicli:

- **selection sort**: il ciclo interno cerca, quello esterno sistema;
- **bubble sort**: il ciclo interno scambia i vicini, quello esterno ripete;
- **insertion sort**: il ciclo esterno prende il prossimo, quello interno lo porta al suo posto.

Nessuno è sempre il migliore: dipende dall'ordine iniziale dei dati. In pratica userete sempre `sorted()` e `.sort()`. Quello che resta di questa lezione è la capacità di leggere e scrivere due cicli che lavorano insieme e di scegliere il confronto giusto (crescente, decrescente, per un campo).

Il laboratorio L06 (17/12) mette insieme cicli annidati e ordinamento in esercizi di difficoltà crescente.

---

## Per approfondire

Argomenti in programma che a lezione non c'è tempo di spiegare: da studiare da soli. Il codice è in `codice/T15_cicli_annidati_ordinamento/esempi.py` (esempi 17-23).


---

### Confrontare ogni elemento con tutti gli altri: il rango

Un'altra domanda tipica: **quanti valori sono più piccoli di questo?** Si chiama **rango** del valore (nella versione più semplice) ed è il numero di valori strettamente minori. Per saperlo di tutti gli elementi serve, per ogni elemento, un giro su tutta la lista:

```python
def rango(valori: list[float]) -> list[int]:
    ranghi: list[int] = []
    for i in range(len(valori)):
        minori: int = 0
        for j in range(len(valori)):
            if valori[j] < valori[i]:
                minori += 1
        ranghi.append(minori)
    return ranghi
```

```python
voti: list[float] = [24, 30, 27, 21, 27]
print(rango(voti))    # [1, 4, 2, 0, 2]
```

Qui `j` parte da 0, non da `i + 1`: ogni valore va confrontato con **tutti** gli altri, anche con quelli che lo precedono. Il confronto è `<` stretto, quindi il valore non viene contato con sé stesso e due voti uguali hanno lo stesso rango (i due 27 hanno entrambi rango 2).

Seguiamo il giro `i = 0`, cioè il voto 24:

```python
voti: list[float] = [24, 30, 27, 21, 27]
i: int = 0
for j in range(len(voti)):
    print(f"j = {j}: {voti[j]} < {voti[i]}? {voti[j] < voti[i]}")
```

Output:

```text
j = 0: 24 < 24? False
j = 1: 30 < 24? False
j = 2: 27 < 24? False
j = 3: 21 < 24? True
j = 4: 27 < 24? False
```

Un solo valore (il 21) è minore di 24, quindi il rango di 24 è 1. In tutto il corpo gira `5 · 5 = 25` volte.

Il rango dice **in che posizione finirebbe un valore se ordinassimo la lista**: il 21 ha rango 0 e andrebbe per primo, il 30 ha rango 4 e andrebbe per ultimo. Gli algoritmi di ordinamento della seconda parte portano davvero ogni valore al suo posto.

---

### Ricerca di duplicati

Per sapere se un valore compare più di una volta si confronta ogni elemento con quelli che seguono. È di nuovo il ciclo con `j` da `i + 1`:

```python
def duplicati(valori: list[int]) -> list[int]:
    trovati: list[int] = []
    for i in range(len(valori)):
        for j in range(i + 1, len(valori)):
            if valori[i] == valori[j] and valori[i] not in trovati:
                trovati.append(valori[i])
    return trovati

matricole: list[int] = [1042, 1017, 1042, 1023, 1017, 1042, 1100]
print(duplicati(matricole))    # [1042, 1017]
```

La condizione `valori[i] not in trovati` evita di elencare due volte lo stesso duplicato: 1042 compare tre volte, ma nel risultato c'è una volta sola.

---

### Tabelle di contingenza semplici

In statistica una **tabella di contingenza** conta quante osservazioni hanno insieme due caratteristiche. Esempio: otto studenti, ciascuno con un corso di laurea e un esito all'esame. Le due caratteristiche stanno in due liste parallele (stessa posizione = stesso studente). La tabella ha una riga per corso e una colonna per esito, e in ogni cella il numero di studenti con quella coppia di valori:

```python
corsi: list[str] = ["Statistica", "Economia", "Statistica", "Statistica",
                    "Economia", "Economia", "Statistica", "Economia"]
esiti: list[str] = ["promosso", "respinto", "promosso", "respinto",
                    "promosso", "promosso", "promosso", "respinto"]

nomi_corsi: list[str] = ["Statistica", "Economia"]
nomi_esiti: list[str] = ["promosso", "respinto"]

contingenza: list[list[int]] = []
for corso in nomi_corsi:
    riga: list[int] = []
    for esito in nomi_esiti:
        conta: int = 0
        for k in range(len(corsi)):
            if corsi[k] == corso and esiti[k] == esito:
                conta += 1
        riga.append(conta)
    contingenza.append(riga)

print(contingenza)    # [[3, 1], [2, 2]]
```

Output:

```text
[[3, 1], [2, 2]]
```

Qui i cicli sono **tre**: `corso` e `esito` costruiscono la tabella (righe e colonne), `k` scorre tutti gli studenti e conta quelli che hanno quel corso e quell'esito insieme. Il corpo più interno gira `2 · 2 · 8 = 32` volte.

```python
for r in range(len(nomi_corsi)):
    print(f"{nomi_corsi[r]}: {contingenza[r][0]} promossi, {contingenza[r][1]} respinti")
```

Output:

```text
Statistica: 3 promossi, 1 respinti
Economia: 2 promossi, 2 respinti
```

| | promosso | respinto | Totale |
|---|---|---|---|
| **Statistica** | 3 | 1 | 4 |
| **Economia** | 2 | 2 | 4 |
| **Totale** | 5 | 3 | 8 |

I totali di riga e di colonna si calcolano con le somme per riga e per colonna che abbiamo già scritto.

---

### Una finestra di valori consecutivi

A volte non servono tutte le coppie, ma **gruppi di `k` valori vicini**. Esempio: gli accessi giornalieri a un sito, e la domanda «quali sono i tre giorni consecutivi con più accessi?». Il ciclo esterno sceglie dove comincia la finestra, quello interno somma i `k` valori della finestra:

```python
def finestra_massima(valori: list[int], k: int) -> int:
    """Posizione di inizio della finestra di k valori consecutivi con somma massima."""
    migliore: int = 0
    somma_massima: int = 0
    for i in range(len(valori) - k + 1):
        somma: int = 0
        for j in range(i, i + k):
            somma += valori[j]
        if i == 0 or somma > somma_massima:
            somma_massima = somma
            migliore = i
    return migliore
```

```python
accessi: list[int] = [120, 95, 140, 180, 160, 90, 110]
inizio: int = finestra_massima(accessi, 3)
print(f"Tre giorni migliori: dal giorno {inizio}")    # 2
```

Le finestre possibili sono `len(valori) - k + 1`: con 7 giorni e `k = 3` sono 5 (l'ultima parte dal giorno 4). Se `range` andasse oltre, `valori[j]` uscirebbe dalla lista. Ecco le somme di tutte le finestre:

```python
accessi: list[int] = [120, 95, 140, 180, 160, 90, 110]
k: int = 3
for i in range(len(accessi) - k + 1):
    somma: int = 0
    for j in range(i, i + k):
        somma += accessi[j]
    print(f"Finestra da {i}: somma {somma}")
```

Output:

```text
Finestra da 0: somma 355
Finestra da 1: somma 415
Finestra da 2: somma 480
Finestra da 3: somma 430
Finestra da 4: somma 360
```

La finestra migliore parte dal giorno 2: 140 + 180 + 160 = 480.

| Giorno | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Accessi | 120 | 95 | **140** | **180** | **160** | 90 | 110 |

Il corpo interno gira `5 · 3 = 15` volte: `(n − k + 1) · k`.

Con `for i in range(n - k + 1)` e `for j in range(i, i + k)` il corpo interno gira `(n − k + 1) · k` volte.

---

### I mattoni: posizione del minimo e controllo dell'ordine

Due piccole funzioni che aiutano a scrivere e a verificare gli ordinamenti. La prima trova **dove** sta il valore più piccolo tra una posizione di partenza e la fine della lista:

```python
def indice_minimo_da(valori: list[float], inizio: int) -> int:
    """Posizione del valore più piccolo tra inizio e la fine della lista."""
    indice: int = inizio
    for j in range(inizio + 1, len(valori)):
        if valori[j] < valori[indice]:
            indice = j
    return indice

voti: list[float] = [22, 27, 18, 25, 30]
print(indice_minimo_da(voti, 0))    # 2: il 18
print(indice_minimo_da(voti, 3))    # 3: il 25
```

Output:

```text
2
3
```

Con questo mattone il selection sort si accorcia, ma fa la stessa cosa:

```python
def selection_sort(valori: list[float]) -> None:
    for i in range(len(valori) - 1):
        k: int = indice_minimo_da(valori, i)
        valori[i], valori[k] = valori[k], valori[i]
```

La seconda controlla se una lista è ordinata: basta guardare i vicini, quindi un ciclo solo.

```python
def e_ordinata(valori: list[float]) -> bool:
    """True se ogni valore è minore o uguale al successivo."""
    for i in range(len(valori) - 1):
        if valori[i] > valori[i + 1]:
            return False
    return True

print(e_ordinata([18, 22, 25]))        # True
print(e_ordinata([22, 27, 18, 25]))    # False
print(e_ordinata([]))                  # True
```

Output:

```text
True
False
True
```

Notate `range(len(valori) - 1)`: l'ultimo elemento non ha un successivo. La lista vuota e quella con un solo elemento sono ordinate: il ciclo non gira e si restituisce `True`.

---

### Pari merito: due studenti con lo stesso voto

Che cosa succede a due studenti con lo stesso voto? Dipende dall'algoritmo. Un ordinamento è **stabile** se due elementi uguali restano nello stesso ordine di partenza. Proviamo con due coppie di voti uguali:

```python
def selection_per_voto(studenti: list[tuple[str, float]]) -> None:
    n: int = len(studenti)
    for i in range(n - 1):
        k: int = i
        for j in range(i + 1, n):
            if studenti[j][1] < studenti[k][1]:
                k = j
        studenti[i], studenti[k] = studenti[k], studenti[i]

esame: list[tuple[str, float]] = [("Anna", 27.0), ("Luca", 25.0),
                                  ("Marco", 27.0), ("Sara", 25.0)]
con_selection: list[tuple[str, float]] = esame.copy()
con_insertion: list[tuple[str, float]] = esame.copy()
selection_per_voto(con_selection)
insertion_sort_per_voto(con_insertion)
print(con_selection)
print(con_insertion)
```

Output:

```text
[('Luca', 25.0), ('Sara', 25.0), ('Marco', 27.0), ('Anna', 27.0)]
[('Luca', 25.0), ('Sara', 25.0), ('Anna', 27.0), ('Marco', 27.0)]
```

Anna e Marco hanno entrambi 27: nella lista di partenza Anna viene prima. Con l'insertion sort restano in quest'ordine, con il selection sort si scambiano. Il motivo: il selection sort scambia elementi anche lontani, e nello scambio il 27 di Anna è finito dopo quello di Marco. Bubble sort e insertion sort scambiano o spostano solo con `>` stretto, e per questo sono stabili.

Quando l'ordine dei pari merito conta (per esempio: a parità di voto, l'ordine alfabetico già esistente), conviene un algoritmo stabile. `sorted()` di Python è stabile.

---

### Applicazioni: la mediana e i valori più alti

Ordinare serve per calcolare la **mediana**: il valore centrale di una lista ordinata (la media dei due centrali se i valori sono un numero pari). Si ordina una **copia**, per non modificare i dati di partenza:

```python
def mediana(valori: list[float]) -> float:
    ordinati: list[float] = valori.copy()      # la lista originale non cambia
    insertion_sort(ordinati)
    n: int = len(ordinati)
    if n % 2 == 1:
        return ordinati[n // 2]
    return (ordinati[n // 2 - 1] + ordinati[n // 2]) / 2

tempi: list[float] = [12.4, 11.8, 13.1, 11.9, 12.9, 12.2]
print(f"Mediana: {mediana(tempi):.2f}")
print(tempi)    # la lista di partenza è com'era
```

Output:

```text
Mediana: 12.30
[12.4, 11.8, 13.1, 11.9, 12.9, 12.2]
```

Con 6 tempi ordinati i due centrali sono 12.2 e 12.4, la cui media è 12.30.

Un altro uso: i valori più alti. Si ordina in modo decrescente e si prendono i primi con lo slicing:

```python
punteggi: list[float] = [22, 27, 18, 25, 30, 24]
migliori: list[float] = punteggi.copy()
selection_sort_decrescente(migliori)
print(migliori[:3])    # [30, 27, 25]
```

Output:

```text
[30, 27, 25]
```
