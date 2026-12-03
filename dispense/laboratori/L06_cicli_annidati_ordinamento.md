# Laboratorio 6 — Cicli annidati e ordinamento

**Prerequisiti:** lezione T15 (Cicli annidati e ordinamento).

Oggi ci sono solo esercizi, in ordine di difficoltà, su cicli annidati, tabelle e ordinamento. Per ogni esercizio create un file `.py` con il nome indicato: dentro scrivete le funzioni richieste, con type hints e docstring, e poi chiamatele sui dati della consegna stampando i risultati. Non serve `input()`: i dati sono già scritti nella consegna. Tutto il codice di un esercizio sta in un solo file. Si comincia con un riscaldamento di 15 passi brevi, tutti nello stesso file. Alla fine c'è una challenge a scelta tra 5 temi: sceglietene uno.

Ogni esercizio ha la consegna, «Da dove partire» (lo scheletro del file: commenti e nomi, il resto lo scrivete voi), un esempio di esecuzione e alcuni casi da provare: il programma è corretto quando dà gli stessi risultati. Gli esercizi extra, in fondo, sono per casa: in laboratorio non si fanno e hanno la soluzione subito sotto la consegna.

**Soluzioni.** Dopo questo laboratorio non c'è una lezione di teoria in cui vederle. Le soluzioni di riscaldamento, esercizi e challenge sono nel file `esercizi.py`, pubblicato online: il link «Soluzione →» di ogni esercizio porta al suo codice, apritelo dopo averci provato. Le soluzioni degli extra stanno sotto la consegna, in questa dispensa.

| # | File | Esercizio |
|---|---|---|
| Passi 1-15 | `riscaldamento.py` | Riscaldamento: coppie, tabelle e scambi |
| 1 | `coppie_vicine.py` | I due studenti più vicini |
| 2 | `tabella_voti.py` | La tabella dei voti |
| 3 | `tre_ordinamenti.py` | Tre modi di ordinare |
| 4 | `classifica.py` | Classifica del corso |
| Challenge | a scelta | Mercati e finanza · Sport · Imprese e marketing · Salute e scienza · Caso e probabilità |
| Extra 1 | `duplicati.py` | Badge duplicati (a casa) |
| Extra 2 | `confronti.py` | Quanti confronti (a casa) |
| Extra 3 | `contingenza.py` | Una tabella di contingenza (a casa) |
| Extra 4 | `pari_merito.py` | Pari merito in classifica (a casa) |

---

## Promemoria

Gli strumenti che servono oggi. I cicli annidati si leggono contando: se l'esterno gira `n` volte e l'interno `m` volte per ogni giro, il corpo gira `n * m` volte. Le funzioni di ordinamento lavorano sul posto: modificano la lista che ricevono e non restituiscono niente. Si possono usare `sum()`, `min()`, `max()`, `abs()` e `sorted()`.

```python
for i in range(n):                  # coppie senza ripetizioni
    for j in range(i + 1, n):
        print(lista[i], lista[j])

tabella: list[list[int]] = [[26, 28], [24, 30]]   # righe e colonne
tabella[1][0]                       # riga 1, colonna 0 -> 24
for c in range(len(tabella[0])):    # scorrere le colonne
    for riga in tabella:
        print(riga[c])

valori[i], valori[j] = valori[j], valori[i]       # scambio sul posto

copia: list[float] = originale.copy()             # per non toccare l'originale
print(copia == sorted(originale))                 # controllo con sorted
```

---

## Riscaldamento (`riscaldamento.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-riscaldamento)

Quindici passi brevi, tutti nello stesso file `riscaldamento.py`: si parte da due cicli che stampano tutte le coppie e si arriva ai gesti che servono agli ordinamenti (scambiare, cercare il minimo, spostare a destra). Le funzioni dei primi passi servono di nuovo più avanti: non cancellatele. Prima di eseguire, provate a prevedere l'output; poi confrontatelo con quello atteso. Dopo ogni passo c'è «Come si fa», che spiega il codice del passo riga per riga: leggetelo dopo averci provato.

### Passo 1 — Tutte le coppie di due liste

- Create `studenti` con "Anna", "Marco", "Giulia" e `turni` con "mattina", "pomeriggio".
- Con due cicli `for`, uno dentro l'altro, stampate ogni studente insieme a ogni turno, nel formato `Anna - mattina`. Prima di eseguire, prevedete quante righe escono.

```
Anna - mattina
Anna - pomeriggio
Marco - mattina
Marco - pomeriggio
Giulia - mattina
Giulia - pomeriggio
```

#### Come si fa — passo 1

```python
studenti: list[str] = ["Anna", "Marco", "Giulia"]
turni: list[str] = ["mattina", "pomeriggio"]
for studente in studenti:          # ciclo esterno
    for turno in turni:            # ciclo interno
        print(f"{studente} - {turno}")
```

- Il ciclo esterno prende uno studente per volta. Per ognuno, il ciclo interno scorre tutti i turni.
- Il corpo del ciclo interno (la `print`) è indentato due volte: sta dentro tutti e due i cicli.
- Anna esce con mattina e pomeriggio, poi si passa a Marco: l'interno ricomincia da capo a ogni giro dell'esterno.
- Righe stampate: 3 studenti per 2 turni, cioè 6.

### Passo 2 — Quante volte gira il corpo

- Con gli stessi due cicli, al posto della `print` aumentate di 1 un contatore `volte`.
- Stampate `volte` e, accanto, il prodotto `len(studenti) * len(turni)`: sono lo stesso numero.

```
Il corpo gira 6 volte
3 * 2 = 6
```

#### Come si fa — passo 2

```python
studenti: list[str] = ["Anna", "Marco", "Giulia"]
turni: list[str] = ["mattina", "pomeriggio"]
volte: int = 0
for studente in studenti:
    for turno in turni:
        volte += 1                 # il corpo gira una volta per ogni coppia
print(f"Il corpo gira {volte} volte")
print(f"{len(studenti)} * {len(turni)} = {len(studenti) * len(turni)}")
```

- `volte` parte da 0 e sta fuori dai cicli: così non si azzera a ogni giro.
- Il corpo del ciclo interno gira una volta per ogni coppia (studente, turno).
- Se l'esterno gira `n` volte e l'interno `m` volte per ogni giro dell'esterno, il corpo gira `n * m` volte.
- Per leggere un ciclo annidato basta contare: quanto gira l'esterno, quanto l'interno.

### Passo 3 — Una lista con sé stessa

- Create `tempi = [12.5, 30.0, 14.0]`: i minuti che tre studenti impiegano per arrivare in università.
- Con due cicli sulla stessa lista stampate ogni coppia `a` e `b` con la differenza assoluta (`abs(a - b)`) con due decimali.
- Contate le righe: quante sono? Guardate le coppie con due valori uguali e quelle che compaiono due volte.

```
12.5 e 12.5: differenza 0.00
12.5 e 30.0: differenza 17.50
12.5 e 14.0: differenza 1.50
30.0 e 12.5: differenza 17.50
30.0 e 30.0: differenza 0.00
30.0 e 14.0: differenza 16.00
14.0 e 12.5: differenza 1.50
14.0 e 30.0: differenza 16.00
14.0 e 14.0: differenza 0.00
```

#### Come si fa — passo 3

```python
tempi: list[float] = [12.5, 30.0, 14.0]
for a in tempi:
    for b in tempi:
        print(f"{a} e {b}: differenza {abs(a - b):.2f}")
```

- I due cicli scorrono la stessa lista: le coppie sono 3 per 3, cioè 9.
- Ci sono le coppie di un valore con sé stesso (12.5 e 12.5), con differenza 0.
- Ogni coppia compare due volte, in un ordine e nell'altro: 12.5 e 30.0, poi 30.0 e 12.5.
- Per confrontare gli studenti a due a due di solito non servono né le coppie con sé stessi né i doppioni: il passo dopo li toglie.

### Passo 4 — Coppie senza ripetizioni

- Con la stessa lista `tempi`, scrivete due cicli sugli indici: `i` con `range(n)` e `j` con `range(i + 1, n)`, dove `n = len(tempi)`.
- Stampate ogni coppia `tempi[i]` e `tempi[j]` con la differenza, come prima. Quante righe escono adesso?

```
12.5 e 30.0: differenza 17.50
12.5 e 14.0: differenza 1.50
30.0 e 14.0: differenza 16.00
```

#### Come si fa — passo 4

```python
tempi: list[float] = [12.5, 30.0, 14.0]
n: int = len(tempi)
for i in range(n):
    for j in range(i + 1, n):      # j parte da i + 1
        print(f"{tempi[i]} e {tempi[j]}: differenza {abs(tempi[i] - tempi[j]):.2f}")
```

- Ora i cicli scorrono gli indici, perché serve sapere dove si è nella lista.
- `j` parte da `i + 1`: quando `i` vale 0, `j` vale 1 e 2; quando `i` vale 1, `j` vale solo 2; quando `i` vale 2, `range(3, 3)` è vuoto.
- Così ogni coppia compare una volta sola e nessun valore è confrontato con sé stesso.
- Le righe sono 3 invece di 9. Nella figura le coppie scelte sono le celle azzurre sopra la diagonale.

### Passo 5 — Contare le coppie

- Con `n = 6` e gli stessi due cicli sugli indici (senza stampare le coppie) contate in `coppie` quante volte gira il corpo.
- Stampate `coppie` e la formula `n * (n - 1) // 2`: devono coincidere.

```
15 coppie, formula 15
```

#### Come si fa — passo 5

```python
n: int = 6
coppie: int = 0
for i in range(n):
    for j in range(i + 1, n):
        coppie += 1
print(f"{coppie} coppie, formula {n * (n - 1) // 2}")
```

- Per `i = 0` il ciclo interno gira 5 volte, per `i = 1` 4 volte, e così via fino a 0 volte: 5 + 4 + 3 + 2 + 1 + 0 = 15.
- In generale le coppie senza ripetizioni di `n` elementi sono `n * (n - 1) / 2`.
- Si usa `//` perché il risultato è un intero: `n * (n - 1)` è sempre pari.
- Con 6 studenti ci sono 15 confronti, con 60 studenti 1770: cresce in fretta.

### Passo 6 — La coppia più vicina

- Con `tempi = [35.0, 12.0, 50.0, 20.0, 41.0]` cercate la coppia di valori con la differenza assoluta più piccola.
- Partite dalla coppia di posizioni 0 e 1; nei cicli annidati (con `j` da `i + 1`) aggiornate `migliore` e `coppia` quando trovate una differenza minore.
- Stampate la coppia e la differenza con due decimali.

```
Coppia più vicina: (35.0, 41.0), differenza 6.00
```

#### Come si fa — passo 6

```python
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
```

- È lo stesso schema del minimo di una lista: si parte da un valore valido e lo si aggiorna quando se ne trova uno migliore.
- Qui il valore da minimizzare è la differenza, e insieme ad essa si tiene da parte la coppia.
- La prima coppia, 35.0 e 12.0, ha differenza 23: le altre la battono se sono più piccole. Alla fine vince 35.0 e 41.0.
- Il confronto è `<` e non `<=`: in caso di parità resta la prima coppia trovata.

### Passo 7 — Una tabella è una lista di liste

- Create `voti = [[26, 28, 30], [24, 25, 27], [30, 29, 28]]`: una riga per studente, una colonna per esame.
- Stampate la seconda riga, il valore in riga 1 e colonna 2, e il numero di righe e di colonne.
- Con un ciclo `for` sulle righe stampate le tre righe una sotto l'altra.

```
[24, 25, 27]
27
3 righe, 3 colonne
[26, 28, 30]
[24, 25, 27]
[30, 29, 28]
```

#### Come si fa — passo 7

```python
voti: list[list[int]] = [[26, 28, 30],
                         [24, 25, 27],
                         [30, 29, 28]]
print(voti[1])                      # una riga intera
print(voti[1][2])                   # riga 1, colonna 2
print(f"{len(voti)} righe, {len(voti[0])} colonne")
for riga in voti:
    print(riga)
```

- Ogni elemento di `voti` è a sua volta una lista: una riga della tabella.
- `voti[1]` è la seconda riga; `voti[1][2]` prende da quella riga l'elemento di indice 2. Prima la riga, poi la colonna.
- `len(voti)` conta le righe, `len(voti[0])` gli elementi della prima riga, cioè le colonne.
- Il ciclo `for riga in voti` dà una riga per volta: ogni `riga` è una lista.

### Passo 8 — Somma e media per riga

- Con la tabella `voti` del passo precedente, per ogni riga calcolate la somma con un ciclo interno.
- Stampate somma e media (due decimali) di ogni riga.

```
Somma 84, media 28.00
Somma 76, media 25.33
Somma 87, media 29.00
```

#### Come si fa — passo 8

```python
voti: list[list[int]] = [[26, 28, 30], [24, 25, 27], [30, 29, 28]]
for riga in voti:
    somma: int = 0                 # si azzera a ogni riga
    for v in riga:
        somma += v
    print(f"Somma {somma}, media {somma / len(riga):.2f}")
```

- Il ciclo esterno prende una riga; l'interno ne somma gli elementi.
- `somma = 0` sta dentro il ciclo esterno ma fuori dall'interno: deve ripartire da zero per ogni riga.
- Se si mettesse prima del ciclo esterno, ogni riga si sommerebbe alle precedenti.
- La media si divide per `len(riga)`, il numero di colonne.

### Passo 9 — Somma e media per colonna

- Sempre con `voti`, per ogni colonna sommate i valori di tutte le righe.
- Il ciclo esterno scorre gli indici di colonna con `range(len(voti[0]))`. Stampate la media di ogni colonna con due decimali.

```
Colonna 0: media 26.67
Colonna 1: media 27.33
Colonna 2: media 28.33
```

#### Come si fa — passo 9

```python
voti: list[list[int]] = [[26, 28, 30], [24, 25, 27], [30, 29, 28]]
for c in range(len(voti[0])):       # c = indice di colonna
    somma: int = 0
    for riga in voti:
        somma += riga[c]            # l'elemento di colonna c
    print(f"Colonna {c}: media {somma / len(voti):.2f}")
```

- Per le colonne non c'è un ciclo pronto: si scorrono gli indici da 0 a `len(voti[0]) - 1`.
- Per ogni indice `c`, il ciclo interno visita tutte le righe e prende l'elemento di posto `c`.
- La media si divide per `len(voti)`, il numero di righe.
- Scambiando i due cicli si perde il conto: la somma ripartirebbe da zero a ogni elemento.

### Passo 10 — Il massimo di una tabella

- Cercate il voto più alto della tabella `voti` e la sua posizione (riga e colonna).
- Partite da `voti[0][0]`; con due cicli sugli indici aggiornate massimo, riga e colonna quando trovate un valore più alto.
- Stampate `Massimo 30 in riga 0, colonna 2` (con i vostri valori).

```
Massimo 30 in riga 0, colonna 2
```

#### Come si fa — passo 10

```python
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
```

- Stesso schema del massimo di una lista, con due indici: la posizione di un valore in una tabella è la coppia (riga, colonna).
- Si aggiornano insieme valore e posizione, altrimenti non si saprebbe più dove si trova il massimo.
- Il 30 compare due volte, in riga 0 e in riga 2: con `>` resta la prima volta che lo si trova.
- Con `>=` si otterrebbe l'ultima posizione: `riga 2, colonna 0`.

### Passo 11 — Duplicati con due cicli

- Create `codici = [4012, 3987, 4012, 4105]`: i codici di quattro badge.
- Con due cicli sugli indici (`j` da `i + 1`) stampate ogni coppia di posizioni in cui compare lo stesso codice, nel formato `4012 compare in posizione 0 e 2`.

```
4012 compare in posizione 0 e 2
```

#### Come si fa — passo 11

```python
codici: list[int] = [4012, 3987, 4012, 4105]
for i in range(len(codici)):
    for j in range(i + 1, len(codici)):
        if codici[i] == codici[j]:   # stesso valore in due posizioni
            print(f"{codici[i]} compare in posizione {i} e {j}")
```

- Ogni coppia di posizioni `(i, j)` è confrontata una volta sola: per questo `j` parte da `i + 1`.
- Se i due valori sono uguali, è un duplicato e se ne stampano le posizioni.
- Se un codice comparisse tre volte, in posizioni 0, 2 e 5, uscirebbero tre coppie: (0, 2), (0, 5) e (2, 5).
- Un valore unico, come 3987, non esce mai.

### Passo 12 — Scambiare due elementi

- Create `valori = [30, 18, 25]` e scambiate i primi due elementi con `valori[0], valori[1] = valori[1], valori[0]`. Stampate la lista.
- Provate poi la versione sbagliata, su una copia della lista: `valori[0] = valori[1]` seguito da `valori[1] = valori[0]`.

```
[18, 30, 25]
[18, 18, 25]
```

#### Come si fa — passo 12

```python
valori: list[int] = [30, 18, 25]
valori[0], valori[1] = valori[1], valori[0]   # scambio
print(valori)

sbagliata: list[int] = [30, 18, 25]
sbagliata[0] = sbagliata[1]        # il 30 è perso
sbagliata[1] = sbagliata[0]
print(sbagliata)
```

- A destra dell'uguale Python costruisce la tupla `(valori[1], valori[0])`, a sinistra la spacchetta nelle due posizioni: lo scambio avviene in un colpo solo.
- Nella versione sbagliata la prima riga copia 18 sopra il 30, che sparisce: la seconda riga copia di nuovo 18.
- Lo scambio è il gesto base di tutti gli ordinamenti di oggi.
- La lista cambia sul posto: non serve `return`.

### Passo 13 — Il minimo da un punto in poi

- Scrivete `indice_minimo(valori: list[float], inizio: int) -> int`, che restituisce la posizione del valore più piccolo tra `inizio` e la fine della lista.
- Con `valori = [27, 19, 30, 21, 24]` stampate `indice_minimo(valori, 0)` e `indice_minimo(valori, 2)`, poi scambiate il primo elemento con il minimo trovato e stampate la lista.

```
Minimo da 0: posizione 1
Minimo da 2: posizione 3
[19, 27, 30, 21, 24]
```

#### Come si fa — passo 13

```python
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
```

- Si tiene da parte la posizione del minimo, non il valore: serve per lo scambio.
- Il ciclo parte da `inizio + 1` perché `inizio` è già il candidato.
- Da 0 il minimo è 19, in posizione 1; da 2 il minimo è 21, in posizione 3.
- Dopo lo scambio il valore più piccolo è al suo posto, in testa: è il primo passo del selection sort.

### Passo 14 — Un passaggio tra vicini

- Con `valori = [27, 19, 30, 21, 24]` scorrete le coppie di elementi vicini: per `k` da 0 a `len(valori) - 2` confrontate `valori[k]` con `valori[k + 1]`.
- Se il primo è maggiore del secondo, scambiateli. Alla fine stampate la lista: dove si trova il valore più grande?

```
[19, 27, 21, 24, 30]
```

#### Come si fa — passo 14

```python
valori: list[float] = [27, 19, 30, 21, 24]
for k in range(len(valori) - 1):          # k da 0 a n - 2
    if valori[k] > valori[k + 1]:         # vicini nell'ordine sbagliato
        valori[k], valori[k + 1] = valori[k + 1], valori[k]
print(valori)
```

- `range(len(valori) - 1)` si ferma a `n - 2`, così `valori[k + 1]` esiste sempre.
- 27 e 19 si scambiano; 27 e 30 restano; 30 e 21 si scambiano; 30 e 24 si scambiano.
- Il 30 viene spinto avanti a ogni confronto e finisce in fondo: un solo passaggio basta a mettere a posto il massimo.
- Il resto della lista non è ancora ordinato: il bubble sort ripete il passaggio.

### Passo 15 — Inserire nel posto giusto

- Con `valori = [19, 27, 30, 21, 24]` i primi tre elementi sono già in ordine. Prendete `x = valori[3]` (il 21).
- Con un ciclo `while` spostate di un posto a destra gli elementi a sinistra di `x` che sono maggiori, poi mettete `x` nel posto lasciato libero. Stampate la lista.

```
[19, 21, 27, 30, 24]
```

#### Come si fa — passo 15

```python
valori: list[float] = [19, 27, 30, 21, 24]
k: int = 3                         # i primi k elementi sono ordinati
x: float = valori[k]               # l'elemento da inserire
j: int = k - 1
while j >= 0 and valori[j] > x:    # finché c'è un maggiore a sinistra
    valori[j + 1] = valori[j]      # lo sposto a destra
    j -= 1
valori[j + 1] = x                  # il posto libero è j + 1
print(valori)
```

- `x` è messo da parte, quindi si può sovrascrivere la sua casella senza perderlo.
- 30 e 27 sono maggiori di 21: si spostano a destra, uno alla volta. Con 19 il ciclo si ferma.
- La condizione `j >= 0` va scritta per prima: a `j = -1` non si deve leggere `valori[j]`.
- `x` va in posizione `j + 1`: è il posto che si è liberato. È il passo dell'insertion sort.

---

## Esercizio 1 — I due studenti più vicini (`coppie_vicine.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-coppie_vicine)

**Consegna**

1. Create la lista `studenti: list[tuple[str, int]] = [("Anna", 27), ("Marco", 22), ("Giulia", 30), ("Luca", 25), ("Sara", 28)]` (nome e voto).
2. Scrivete `coppia_piu_vicina(studenti: list[tuple[str, int]]) -> tuple[str, str, int]`, che con due cicli (`j` da `i + 1`) restituisce i nomi dei due studenti con i voti più vicini e la differenza.
3. Con un altro doppio ciclo stampate le coppie con differenza al massimo 2, contando quante coppie avete confrontato in tutto.
4. Stampate il numero di coppie e la coppia più vicina.

**Da dove partire**

I commenti seguono i passi della consegna: ogni commento corrisponde a una o più righe di codice, da scrivere subito sotto. Al posto di `...` scrivete il vostro codice.

```python
# 1. dati
studenti: list[tuple[str, int]] = [("Anna", 27), ...]

# 2. funzione: i due studenti con i voti più vicini
def coppia_piu_vicina(studenti: list[tuple[str, int]]) -> tuple[str, str, int]:
    """Restituisce i due studenti con i voti più vicini e la differenza."""
    # parto dalla prima coppia (posizioni 0 e 1)
    # due cicli sugli indici: i, poi j da i + 1
    #     calcolo la differenza dei voti
    #     se è minore della migliore, aggiorno i due nomi e la differenza
    # restituisco i due nomi e la differenza
    ...

# 3. coppie con differenza al massimo 2, e conteggio delle coppie
coppie: int = 0
# due cicli sugli indici, con j da i + 1:
#     aumento coppie
#     se la differenza è al massimo 2, stampo la coppia

# 4. stampo il numero di coppie e la coppia più vicina
```

**Esempio di esecuzione**

```
Anna e Luca: differenza 2
Anna e Sara: differenza 1
Giulia e Sara: differenza 2
Coppie confrontate: 10
Più vicini: Anna e Sara (differenza 1)
```

**Provate anche**

- aggiungete `("Dino", 26)` alla lista → `Anna e Dino: differenza 1` / `Luca e Dino: differenza 1` / `Sara e Dino: differenza 2` / `Coppie confrontate: 15`
- il voto di Luca diventa 28 → `Anna e Luca: differenza 1` / `Giulia e Luca: differenza 2` / `Luca e Sara: differenza 0` / `Più vicini: Luca e Sara (differenza 0)`
- soglia 0 al posto di 2 (`differenza <= 0`) → non esce nessuna coppia, ma `Coppie confrontate: 10` e `Più vicini: Anna e Sara (differenza 1)` restano uguali

---

## Esercizio 2 — La tabella dei voti (`tabella_voti.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-tabella_voti)

**Consegna**

1. Create `esami = ["Analisi", "Statistica", "Informatica"]`, `nomi = ["Anna", "Marco", "Giulia", "Luca"]` e la tabella dei voti `tabella: list[list[int]]` della tabella qui sotto: una riga per studente, una colonna per esame.
2. Scrivete `medie_righe(tabella) -> list[float]` e `medie_colonne(tabella) -> list[float]`, con due cicli annidati ciascuna.
3. Scrivete `posizione_massimo(tabella) -> tuple[int, int]`, che restituisce riga e colonna del voto più alto (con `>` resta il primo).
4. Stampate la media di ogni studente e di ogni esame con due decimali, il voto massimo con chi l'ha preso e in quale esame, e l'esame con la media più bassa.

| Studente | Analisi | Statistica | Informatica |
|---|---|---|---|
| Anna | 23 | 27 | 25 |
| Marco | 29 | 30 | 28 |
| Giulia | 21 | 24 | 26 |
| Luca | 27 | 26 | 29 |

**Da dove partire**

I commenti seguono i passi della consegna: ogni commento corrisponde a una o più righe di codice, da scrivere subito sotto. Al posto di `...` scrivete il vostro codice.

```python
# 1. dati
esami: list[str] = ["Analisi", "Statistica", "Informatica"]
nomi: list[str] = ["Anna", "Marco", "Giulia", "Luca"]
tabella: list[list[int]] = [[23, 27, 25], ...]

# 2. funzioni
def medie_righe(tabella: list[list[int]]) -> list[float]:
    """Media di ogni riga."""
    # lista medie vuota
    # per ogni riga: somma = 0, ciclo interno sugli elementi, aggiungo la media
    # restituisco la lista
    ...

def medie_colonne(tabella: list[list[int]]) -> list[float]:
    """Media di ogni colonna."""
    # per ogni indice di colonna c: somma = 0, ciclo interno sulle righe (riga[c])
    ...

def posizione_massimo(tabella: list[list[int]]) -> tuple[int, int]:
    """Restituisce riga e colonna del valore più alto."""
    # parto da (0, 0); due cicli sugli indici; aggiorno se trovo un valore più alto
    ...

# 3. stampo la media di ogni studente (nome e media)
# 4. stampo la media di ogni esame
# 5. stampo il voto massimo, chi l'ha preso e in quale esame
# 6. stampo l'esame con la media più bassa (min e index sulla lista delle medie)
```

**Esempio di esecuzione**

```
Anna: 25.00
Marco: 29.00
Giulia: 23.67
Luca: 27.33
Analisi: 25.00
Statistica: 26.75
Informatica: 27.00
Voto massimo: 30, Marco in Statistica
Esame più difficile: Analisi
```

**Provate anche**

- aggiungete la riga `[30, 30, 30]` per Sara → `Sara: 30.00` / `Analisi: 26.00` / `Statistica: 27.40` / `Informatica: 27.60`
- `tabella[2][0]` diventa 30 → `Giulia: 26.67` / `Analisi: 27.25` / `Esame più difficile: Statistica`

---

## Esercizio 3 — Tre modi di ordinare (`tre_ordinamenti.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-tre_ordinamenti)

**Consegna**

1. Scrivete tre funzioni che ordinano la lista sul posto, dal più piccolo al più grande, e non restituiscono niente: `selection_sort(valori: list[float]) -> None`, `bubble_sort(valori: list[float]) -> None` e `insertion_sort(valori: list[float]) -> None`.
2. Selection sort: per ogni posizione `i` cercate il minimo da `i` in poi e scambiatelo con l'elemento in `i`.
3. Bubble sort: ripetete il passaggio tra vicini; se in un passaggio non avviene nessuno scambio, la lista è ordinata e il ciclo si ferma subito.
4. Insertion sort: per ogni `k` da 1, prendete `valori[k]` e inseritelo nel posto giusto tra i primi `k` elementi, già in ordine.
5. Con `tempi = [35.0, 12.5, 50.0, 20.0, 18.5, 41.0]` provate le tre funzioni, ognuna su una copia (`tempi.copy()`): stampate il risultato e se è uguale a `sorted(tempi)`. Alla fine stampate `tempi`: non è cambiata.

**Da dove partire**

I commenti seguono i passi della consegna: ogni commento corrisponde a una o più righe di codice, da scrivere subito sotto. Al posto di `...` scrivete il vostro codice.

```python
def selection_sort(valori: list[float]) -> None:
    """Ordina sul posto: a ogni giro porta il minimo in posizione i."""
    n: int = len(valori)
    # per i da 0 a n - 2:
    #     pos = i (posizione del minimo)
    #     per j da i + 1 a n - 1: se valori[j] < valori[pos], pos = j
    #     scambio valori[i] con valori[pos]
    ...

def bubble_sort(valori: list[float]) -> None:
    """Ordina sul posto: scambia i vicini fuori ordine, finché serve."""
    # ripeto il passaggio al massimo n - 1 volte:
    #     scambiato = False
    #     per k da 0 a n - 2 (meno i passaggi già fatti):
    #         se valori[k] > valori[k + 1]: scambio e scambiato = True
    #     se non ho scambiato niente: esco (break)
    ...

def insertion_sort(valori: list[float]) -> None:
    """Ordina sul posto: inserisce ogni elemento tra quelli già ordinati."""
    # per k da 1 a n - 1:
    #     x = valori[k], j = k - 1
    #     finché j >= 0 e valori[j] > x: sposto valori[j] a destra, j -= 1
    #     metto x in valori[j + 1]
    ...

# provo le tre funzioni su copie di tempi
tempi: list[float] = [35.0, 12.5, 50.0, 20.0, 18.5, 41.0]
# per ognuna: copia, ordino, stampo il risultato e il confronto con sorted(tempi)
# alla fine stampo tempi
```

**Esempio di esecuzione**

```
selection_sort: [12.5, 18.5, 20.0, 35.0, 41.0, 50.0] True
bubble_sort: [12.5, 18.5, 20.0, 35.0, 41.0, 50.0] True
insertion_sort: [12.5, 18.5, 20.0, 35.0, 41.0, 50.0] True
Originale: [35.0, 12.5, 50.0, 20.0, 18.5, 41.0]
```

**Provate anche**

- lista vuota, `tempi = []` → `selection_sort: [] True` / `bubble_sort: [] True` / `insertion_sort: [] True` / `Originale: []`
- lista già ordinata `[1.0, 2.0, 3.0, 4.0]` → `selection_sort: [1.0, 2.0, 3.0, 4.0] True` / `bubble_sort: [1.0, 2.0, 3.0, 4.0] True` / `insertion_sort: [1.0, 2.0, 3.0, 4.0] True` / `Originale: [1.0, 2.0, 3.0, 4.0]`
- valori ripetuti `[3.0, 1.0, 3.0, 1.0]` → `selection_sort: [1.0, 1.0, 3.0, 3.0] True` / `bubble_sort: [1.0, 1.0, 3.0, 3.0] True` / `insertion_sort: [1.0, 1.0, 3.0, 3.0] True` / `Originale: [3.0, 1.0, 3.0, 1.0]`
- `copia.sort()` al posto della vostra funzione → stesso risultato: in pratica si usa quello di Python

---

## Esercizio 4 — Classifica del corso (`classifica.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-classifica)

**Consegna**

1. Create `voti = [24, 30, 18, 27, 22]` e `studenti: list[tuple[str, float]] = [("Marco", 26.4), ("Anna", 28.1), ("Sara", 27.2), ("Luca", 24.9), ("Giulia", 29.3)]` (nome e media).
2. Scrivete `ordina_decrescente(valori: list[float]) -> None`: un selection sort in cui cercate il massimo invece del minimo, così la lista esce dal più grande al più piccolo.
3. Scrivete `ordina_per_media(studenti: list[tuple[str, float]]) -> None`: un insertion sort sul posto che confronta la media (`s[1]`) e ordina dalla più alta alla più bassa.
4. Scrivete `ordina_per_nome(studenti: list[tuple[str, float]]) -> None`: lo stesso algoritmo, ma confrontando il nome (`s[0]`) in ordine alfabetico.
5. Stampate i voti ordinati, la classifica numerata con la media a due decimali e i nomi in ordine alfabetico separati da virgole.

**Da dove partire**

I commenti seguono i passi della consegna: ogni commento corrisponde a una o più righe di codice, da scrivere subito sotto. Al posto di `...` scrivete il vostro codice.

```python
# 1. dati
voti: list[int] = [24, 30, 18, 27, 22]
studenti: list[tuple[str, float]] = [("Marco", 26.4), ...]

# 2. selection sort decrescente: cerco il massimo invece del minimo
def ordina_decrescente(valori: list[float]) -> None:
    """Ordina sul posto dal più grande al più piccolo."""
    ...

# 3. insertion sort sulle tuple, confronto la media s[1], decrescente
def ordina_per_media(studenti: list[tuple[str, float]]) -> None:
    """Insertion sort sul posto: media decrescente."""
    ...

# 4. lo stesso algoritmo, confronto il nome s[0], alfabetico
def ordina_per_nome(studenti: list[tuple[str, float]]) -> None:
    """Insertion sort sul posto: nome in ordine alfabetico."""
    ...

# 5. chiamo le funzioni e stampo:
#    i voti decrescenti
#    la classifica numerata (posizione, nome, media)
#    i nomi in ordine alfabetico, separati da virgole (", ".join(...))
```

**Esempio di esecuzione**

```
Voti decrescenti: [30, 27, 24, 22, 18]
1. Giulia: 29.30
2. Anna: 28.10
3. Sara: 27.20
4. Marco: 26.40
5. Luca: 24.90
Per nome: Anna, Giulia, Luca, Marco, Sara
```

**Provate anche**

- aggiungete `("Elena", 27.5)` → `3. Elena: 27.50` / `4. Sara: 27.20` / `5. Marco: 26.40` / `6. Luca: 24.90`
- in `ordina_decrescente` scrivete `<` al posto di `>` → `Voti decrescenti: [18, 22, 24, 27, 30]`
- in `ordina_per_media` scrivete `>` al posto di `<` (`studenti[j][1] > s[1]`) → la classifica si rovescia: `1. Luca: 24.90` in testa e `5. Giulia: 29.30` in fondo

---

## Challenge a scelta

Scegliete un tema. Le cinque challenge hanno la stessa difficoltà e usano gli stessi strumenti: cambiano la storia e i dati. Ogni tema continua nei laboratori successivi.

| Tema | Challenge | File |
|---|---|---|
| Mercati e finanza | Titoli a confronto | `ch_mercati.py` |
| Sport | Il campionato a punti | `ch_sport.py` |
| Imprese e marketing | Le vendite a settimane | `ch_negozio.py` |
| Salute e scienza | Le visite dello studio | `ch_salute.py` |
| Caso e probabilità | Il torneo dei dadi | `ch_probabilita.py` |

**Tutte le challenge chiedono:**

- I dati sono in una tabella (lista di liste) e in due liste di nomi, per le righe e per le colonne. Nessun dato è sbagliato: qui si calcola e si ordina.
- Quattro funzioni, ciascuna con type hints e docstring di una riga; le funzioni non stampano, a stampare ci pensa il programma principale.
- Cicli annidati per medie e coppie, un ordinamento scritto da voi (niente `sorted()` per ordinare: serve solo per il controllo).

---

### Challenge · Mercati e finanza — Titoli a confronto (`ch_mercati.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-ch_mercati)

**Consegna**

Giulia ha seguito quattro titoli del suo portafoglio per quattro giorni. La tabella riporta il rendimento giornaliero in percentuale: una riga per titolo, una colonna per giorno.

1. Create `nomi`, `colonne` e `tabella: list[list[float]]` con i dati della tabella (una riga per titolo, una colonna per giorno).
2. Scrivete `medie_righe(tabella: list[list[float]]) -> list[float]` e `medie_colonne(tabella: list[list[float]]) -> list[float]`, con due cicli annidati ciascuna.
3. Scrivete `coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]`: con due cicli (`j` da `i + 1`) restituisce i due nomi con le medie più vicine e la differenza.
4. Scrivete `ordina_decrescente(coppie: list[tuple[str, float]]) -> None`: ordina sul posto una lista di coppie (nome, media), dal rendimento medio più alto, confrontando `c[1]`. Scegliete voi uno dei tre algoritmi.
5. Stampate la media di ogni riga e di ogni colonna, la coppia più vicina e la classifica numerata (due decimali). Alla fine stampate se i valori della classifica sono uguali a `sorted(medie, reverse=True)`.

| Titolo | 01/12 | 02/12 | 03/12 | 04/12 |
|---|---|---|---|---|
| ENRG | 2.1 | 0.6 | -1.4 | 1.3 |
| BANK | -1.6 | 1.4 | 0.8 | -0.2 |
| TECH | 2.4 | 1.2 | -0.8 | 1.4 |
| MIB | 0.9 | -0.5 | 1.1 | 0.3 |

**Esempio di esecuzione**

```
ENRG: rendimento medio 0.65%
BANK: rendimento medio 0.10%
TECH: rendimento medio 1.05%
MIB: rendimento medio 0.45%
01/12: media del mercato 0.95%
02/12: media del mercato 0.68%
03/12: media del mercato -0.07%
04/12: media del mercato 0.70%
Titoli più simili: ENRG e MIB (differenza 0.20)
1. TECH: 1.05
2. ENRG: 0.65
3. MIB: 0.45
4. BANK: 0.10
Uguale a sorted: True
```

**Provate anche**

- il rendimento di BANK del 03/12 diventa `2.8` → `BANK: rendimento medio 0.60%` / `03/12: media del mercato 0.42%` / `Titoli più simili: ENRG e BANK (differenza 0.05)` / `3. BANK: 0.60`
- il rendimento di MIB del 01/12 diventa `-0.3` → `MIB: rendimento medio 0.15%` / `01/12: media del mercato 0.65%` / `Titoli più simili: BANK e MIB (differenza 0.05)` / `3. MIB: 0.15`

---

### Challenge · Sport — Il campionato a punti (`ch_sport.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-ch_sport)

**Consegna**

Quattro piloti, quattro gare. La tabella riporta i punti ottenuti da ogni pilota in ogni gara: una riga per pilota, una colonna per gara.

1. Create `nomi`, `colonne` e `tabella: list[list[float]]` con i dati della tabella (una riga per pilota, una colonna per gara).
2. Scrivete `medie_righe(tabella: list[list[float]]) -> list[float]` e `medie_colonne(tabella: list[list[float]]) -> list[float]`, con due cicli annidati ciascuna.
3. Scrivete `coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]`: con due cicli (`j` da `i + 1`) restituisce i due nomi con le medie più vicine e la differenza.
4. Scrivete `ordina_decrescente(coppie: list[tuple[str, float]]) -> None`: ordina sul posto una lista di coppie (nome, media), dal media di punti più alta, confrontando `c[1]`. Scegliete voi uno dei tre algoritmi.
5. Stampate la media di ogni riga e di ogni colonna, la coppia più vicina e la classifica numerata (due decimali). Alla fine stampate se i valori della classifica sono uguali a `sorted(medie, reverse=True)`.

| Pilota | Gara 1 | Gara 2 | Gara 3 | Gara 4 |
|---|---|---|---|---|
| Ferri | 25 | 18 | 15 | 25 |
| Lanza | 18 | 25 | 12 | 16 |
| Moro | 15 | 12 | 25 | 18 |
| Neri | 12 | 15 | 18 | 10 |

**Esempio di esecuzione**

```
Ferri: 20.75 punti a gara
Lanza: 17.75 punti a gara
Moro: 17.50 punti a gara
Neri: 13.75 punti a gara
Gara 1: 17.50 punti in media
Gara 2: 17.50 punti in media
Gara 3: 17.50 punti in media
Gara 4: 17.25 punti in media
Piloti più vicini: Lanza e Moro (differenza 0.25)
1. Ferri: 20.75
2. Lanza: 17.75
3. Moro: 17.50
4. Neri: 13.75
Uguale a sorted: True
```

**Provate anche**

- Neri prende 20 punti nella gara 4 → `Neri: 16.25 punti a gara` / `Gara 4: 19.75 punti in media` / `4. Neri: 16.25`
- Moro prende 18 punti nella gara 3 → `Moro: 15.75 punti a gara` / `Gara 3: 15.75 punti in media` / `Piloti più vicini: Lanza e Moro (differenza 2.00)` / `3. Moro: 15.75`

---

### Challenge · Imprese e marketing — Le vendite a settimane (`ch_negozio.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-ch_negozio)

**Consegna**

Il negozio online ha venduto quattro prodotti per quattro settimane. La tabella riporta i pezzi venduti: una riga per prodotto, una colonna per settimana.

1. Create `nomi`, `colonne` e `tabella: list[list[float]]` con i dati della tabella (una riga per prodotto, una colonna per settimana).
2. Scrivete `medie_righe(tabella: list[list[float]]) -> list[float]` e `medie_colonne(tabella: list[list[float]]) -> list[float]`, con due cicli annidati ciascuna.
3. Scrivete `coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]`: con due cicli (`j` da `i + 1`) restituisce i due nomi con le medie più vicine e la differenza.
4. Scrivete `ordina_decrescente(coppie: list[tuple[str, float]]) -> None`: ordina sul posto una lista di coppie (nome, media), dal media di pezzi più alta, confrontando `c[1]`. Scegliete voi uno dei tre algoritmi.
5. Stampate la media di ogni riga e di ogni colonna, la coppia più vicina e la classifica numerata (due decimali). Alla fine stampate se i valori della classifica sono uguali a `sorted(medie, reverse=True)`.

| Prodotto | Sett. 1 | Sett. 2 | Sett. 3 | Sett. 4 |
|---|---|---|---|---|
| zaino | 3 | 5 | 4 | 6 |
| borraccia | 10 | 8 | 12 | 9 |
| quaderno | 30 | 25 | 30 | 27 |
| cuffie | 2 | 4 | 2 | 5 |

**Esempio di esecuzione**

```
zaino: 4.50 pezzi a settimana
borraccia: 9.75 pezzi a settimana
quaderno: 28.00 pezzi a settimana
cuffie: 3.25 pezzi a settimana
Sett. 1: 11.25 pezzi per prodotto
Sett. 2: 10.50 pezzi per prodotto
Sett. 3: 12.00 pezzi per prodotto
Sett. 4: 11.75 pezzi per prodotto
Prodotti più vicini: zaino e cuffie (differenza 1.25)
1. quaderno: 28.00
2. borraccia: 9.75
3. zaino: 4.50
4. cuffie: 3.25
Uguale a sorted: True
```

**Provate anche**

- le cuffie vendono `[2, 4, 6, 12]` → `cuffie: 6.00 pezzi a settimana` / `Sett. 3: 13.00 pezzi per prodotto` / `Sett. 4: 13.50 pezzi per prodotto` / `Prodotti più vicini: zaino e cuffie (differenza 1.50)`
- lo zaino vende `[3, 5, 4, 20]` → `zaino: 8.00 pezzi a settimana` / `Sett. 4: 15.25 pezzi per prodotto` / `Prodotti più vicini: zaino e borraccia (differenza 1.75)` / `3. zaino: 8.00`

---

### Challenge · Salute e scienza — Le visite dello studio (`ch_salute.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-ch_salute)

**Consegna**

Quattro pazienti dello studio vengono visitati quattro volte. La tabella riporta la pressione sistolica in mmHg: una riga per paziente, una colonna per visita.

1. Create `nomi`, `colonne` e `tabella: list[list[float]]` con i dati della tabella (una riga per paziente, una colonna per visita).
2. Scrivete `medie_righe(tabella: list[list[float]]) -> list[float]` e `medie_colonne(tabella: list[list[float]]) -> list[float]`, con due cicli annidati ciascuna.
3. Scrivete `coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]`: con due cicli (`j` da `i + 1`) restituisce i due nomi con le medie più vicine e la differenza.
4. Scrivete `ordina_decrescente(coppie: list[tuple[str, float]]) -> None`: ordina sul posto una lista di coppie (nome, media), dal pressione media più alta, confrontando `c[1]`. Scegliete voi uno dei tre algoritmi.
5. Stampate la media di ogni riga e di ogni colonna, la coppia più vicina e la classifica numerata (due decimali). Alla fine stampate se i valori della classifica sono uguali a `sorted(medie, reverse=True)`.

| Paziente | Visita 1 | Visita 2 | Visita 3 | Visita 4 |
|---|---|---|---|---|
| P01 | 152 | 146 | 138 | 135 |
| P02 | 148 | 147 | 145 | 146 |
| P03 | 160 | 151 | 149 | 144 |
| P04 | 155 | 150 | 144 | 142 |

**Esempio di esecuzione**

```
P01: pressione media 142.75 mmHg
P02: pressione media 146.50 mmHg
P03: pressione media 151.00 mmHg
P04: pressione media 147.75 mmHg
Visita 1: 153.75 mmHg in media
Visita 2: 148.50 mmHg in media
Visita 3: 144.00 mmHg in media
Visita 4: 141.75 mmHg in media
Pazienti più simili: P02 e P04 (differenza 1.25)
1. P03: 151.00
2. P04: 147.75
3. P02: 146.50
4. P01: 142.75
Uguale a sorted: True
```

**Provate anche**

- P02 alla visita 4 misura `140` → `P02: pressione media 145.00 mmHg` / `Visita 4: 140.25 mmHg in media` / `Pazienti più simili: P01 e P02 (differenza 2.25)` / `3. P02: 145.00`
- P01 alla visita 1 misura `170` → `P01: pressione media 147.25 mmHg` / `Visita 1: 158.25 mmHg in media` / `Pazienti più simili: P01 e P04 (differenza 0.50)` / `3. P01: 147.25`

---

### Challenge · Caso e probabilità — Il torneo dei dadi (`ch_probabilita.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-ch_probabilita)

**Consegna**

Quattro giocatori giocano quattro round con due dadi. La tabella riporta la somma dei due dadi di ogni round: una riga per giocatore, una colonna per round.

1. Create `nomi`, `colonne` e `tabella: list[list[float]]` con i dati della tabella (una riga per giocatore, una colonna per round).
2. Scrivete `medie_righe(tabella: list[list[float]]) -> list[float]` e `medie_colonne(tabella: list[list[float]]) -> list[float]`, con due cicli annidati ciascuna.
3. Scrivete `coppia_vicina(nomi: list[str], medie: list[float]) -> tuple[str, str, float]`: con due cicli (`j` da `i + 1`) restituisce i due nomi con le medie più vicine e la differenza.
4. Scrivete `ordina_decrescente(coppie: list[tuple[str, float]]) -> None`: ordina sul posto una lista di coppie (nome, media), dal somma media più alta, confrontando `c[1]`. Scegliete voi uno dei tre algoritmi.
5. Stampate la media di ogni riga e di ogni colonna, la coppia più vicina e la classifica numerata (due decimali). Alla fine stampate se i valori della classifica sono uguali a `sorted(medie, reverse=True)`.

| Giocatore | Round 1 | Round 2 | Round 3 | Round 4 |
|---|---|---|---|---|
| Ada | 7 | 3 | 11 | 8 |
| Bea | 12 | 7 | 4 | 7 |
| Ciro | 5 | 9 | 6 | 12 |
| Dino | 8 | 2 | 9 | 5 |

**Esempio di esecuzione**

```
Ada: somma media 7.25
Bea: somma media 7.50
Ciro: somma media 8.00
Dino: somma media 6.00
Round 1: somma media 8.00
Round 2: somma media 5.25
Round 3: somma media 7.50
Round 4: somma media 8.00
Giocatori più vicini: Ada e Bea (differenza 0.25)
1. Ciro: 8.00
2. Bea: 7.50
3. Ada: 7.25
4. Dino: 6.00
Uguale a sorted: True
```

**Provate anche**

- Dino fa `[8, 12, 9, 12]` → `Dino: somma media 10.25` / `Round 2: somma media 7.75` / `Round 4: somma media 9.75` / `1. Dino: 10.25`
- Ada fa `[7, 3, 11, 12]` → `Ada: somma media 8.25` / `Round 4: somma media 9.00` / `Giocatori più vicini: Ada e Ciro (differenza 0.25)` / `1. Ada: 8.25`

---

## Domande di verifica

1. Due cicli annidati scorrono una lista di 5 elementi e una di 8: quante volte gira il corpo? E se `j` parte da `i + 1` su una lista sola di 8 elementi?
2. In `coppie_vicine.py`, perché `j` parte da `i + 1` e non da 0? Cosa cambierebbe nel risultato e nel numero di confronti?
3. In `tabella_voti.py`, perché per le colonne serve `range(len(tabella[0]))` e non basta `for riga in tabella`? Dove va scritto `somma = 0`?
4. In `tre_ordinamenti.py`, cosa fa `bubble_sort` su una lista già ordinata con l'uscita anticipata? E senza? E `selection_sort`?
5. In `classifica.py`, cosa si cambia nel codice per ordinare dal più grande al più piccolo? Perché con le tuple si confronta `s[1]`?

---

## Esercizi extra

Questi esercizi non si fanno in laboratorio: sono materiale in più per allenarsi a casa, nello stesso ordine di difficoltà. Sotto ogni consegna c'è la soluzione: provate prima da soli e guardatela solo alla fine, per confrontarla con la vostra.

---

### Extra 1 — Badge duplicati (`duplicati.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-duplicati)

**Consegna**

1. Create `codici: list[int] = [4012, 3987, 4012, 4105, 3987, 4012, 4200]`: i codici letti all'ingresso di un'aula.
2. Scrivete `duplicati(valori: list[int]) -> list[int]`, che con due cicli (`j` da `i + 1`) restituisce i valori che compaiono più volte, ognuno una volta sola (controllate con `not in`).
3. Scrivete `posizioni(valori: list[int], v: int) -> list[int]`, con le posizioni in cui compare `v`, e `senza_duplicati(valori: list[int]) -> list[int]`, che tiene la prima occorrenza di ogni valore.
4. Stampate per ogni duplicato le sue posizioni, quanti codici si possono togliere e la lista senza duplicati.

**Esempio di esecuzione**

```
4012: posizioni [0, 2, 5]
3987: posizioni [1, 4]
Codici da togliere: 3
Senza duplicati: [4012, 3987, 4105, 4200]
```

**Provate anche**

- aggiungete `4105` in fondo alla lista → `4105: posizioni [3, 7]` / `Codici da togliere: 4`
- lista senza ripetizioni `[1, 2, 3]` → `Codici da togliere: 0` / `Senza duplicati: [1, 2, 3]`

**Soluzione**

```python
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
```

---

### Extra 2 — Quanti confronti (`confronti.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-confronti)

**Consegna**

1. Riscrivete i tre ordinamenti in modo che restituiscano il numero di confronti tra due elementi della lista: `selection_sort_conta`, `bubble_sort_conta` e `insertion_sort_conta`, tutte con `valori: list[int]` e tipo di ritorno `int`. Nell'insertion sort scrivete il ciclo `while j >= 0:` con il confronto dentro e un `break`, così da contare ogni confronto.
2. Tre liste di 8 elementi: `casuale = [35, 12, 50, 20, 18, 41, 27, 9]`, `ordinata = sorted(casuale)` e `inversa = ordinata[::-1]`.
3. Per ogni algoritmo stampate i confronti sulle tre liste (ognuna su una copia). Quali algoritmi cambiano numero di confronti al variare dell'ordine iniziale?

**Esempio di esecuzione**

```
selection: 28 28 28
bubble: 28 7 28
insertion: 22 7 28
```

**Provate anche**

- liste di 4 elementi, `casuale = [3, 1, 4, 2]` → `selection: 6 6 6` / `bubble: 6 3 6` / `insertion: 5 3 6`
- `casuale` con 10 elementi `[35, 12, 50, 20, 18, 41, 27, 9, 3, 44]` → `selection: 45 45 45` / `bubble: 45 9 45` / `insertion: 32 9 45`

**Soluzione**

```python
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
```

---

### Extra 3 — Una tabella di contingenza (`contingenza.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-contingenza)

**Consegna**

1. Il corso ha 50 iscritti. La tabella riporta quanti hanno ottenuto ogni esito all'appello, divisi tra frequentanti e non frequentanti (tabella qui sotto). Create `righe`, `esiti` e `tabella: list[list[int]]`.
2. Scrivete `totali_righe(tabella: list[list[int]]) -> list[int]` e `totali_colonne(tabella: list[list[int]]) -> list[int]`, con cicli annidati.
3. Per ogni riga stampate il totale e la frequenza relativa di ogni esito con `.1%`.
4. Stampate i totali per esito e il totale generale.

| Gruppo | non superato | 18-24 | 25-30 |
|---|---|---|---|
| frequentanti | 4 | 12 | 14 |
| non frequentanti | 9 | 8 | 3 |

**Esempio di esecuzione**

```
frequentanti: totale 30, non superato 13.3%, 18-24 40.0%, 25-30 46.7%
non frequentanti: totale 20, non superato 45.0%, 18-24 40.0%, 25-30 15.0%
Totali per esito: [13, 20, 17]
Totale generale: 50
```

**Provate anche**

- i frequentanti passano da 14 a 20 con il voto 25-30 (`[4, 12, 20]`) → `frequentanti: totale 36, non superato 11.1%, 18-24 33.3%, 25-30 55.6%` / `Totali per esito: [13, 20, 23]` / `Totale generale: 56`
- i non frequentanti sono `[9, 8, 0]` → `non frequentanti: totale 17, non superato 52.9%, 18-24 47.1%, 25-30 0.0%` / `Totali per esito: [13, 20, 14]` / `Totale generale: 47`

**Soluzione**

```python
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
```

---

### Extra 4 — Pari merito in classifica (`pari_merito.py`)

[Soluzione →](../../codice/L06_cicli_annidati_ordinamento/esercizi.html#sol-pari_merito)

**Consegna**

1. Create `studenti: list[tuple[str, float]] = [("Marco", 26.4), ("Anna", 28.1), ("Sara", 26.4), ("Luca", 24.9), ("Giulia", 28.1)]`.
2. Scrivete `viene_prima(a: tuple[str, float], b: tuple[str, float]) -> bool`: vero se `a` va prima di `b`, cioè se ha la media più alta e, a parità di media, il nome che viene prima in ordine alfabetico.
3. Scrivete `ordina(studenti: list[tuple[str, float]]) -> None`: un selection sort sul posto che al posto del confronto `<` usa `viene_prima`.
4. Stampate la classifica numerata, con la media a due decimali.

**Esempio di esecuzione**

```
1. Anna: 28.10
2. Giulia: 28.10
3. Marco: 26.40
4. Sara: 26.40
5. Luca: 24.90
```

**Provate anche**

- aggiungete `("Elena", 28.1)` → `2. Elena: 28.10` / `3. Giulia: 28.10` / `4. Marco: 26.40` / `5. Sara: 26.40`
- Luca ha `26.4` → `3. Luca: 26.40` / `4. Marco: 26.40` / `5. Sara: 26.40`

**Soluzione**

```python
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
```

---

## Soluzioni

Non c'è una lezione di teoria dopo il 17/12 in cui vedere le soluzioni. Quelle di riscaldamento, esercizi e challenge sono nel file `esercizi.py`, pubblicato online (link «Soluzione →»). Quelle degli extra sono sotto la consegna, in questa dispensa. Provate sempre prima da soli.
