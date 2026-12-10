# Laboratorio 5 — Classi e oggetti

**Prerequisiti:** lezioni T13 (Programmazione a oggetti).

Create un file `.py` per esercizio, con il nome indicato. Definite le classi con type hints per attributi e metodi, poi usatele con i dati della consegna e stampate i risultati. I dati sono nella consegna: scriveteli nel file, senza `input()`. Si comincia dal riscaldamento: 12 passi brevi, tutti in `riscaldamento.py`. Proseguite con gli esercizi in ordine di difficoltà e scegliete una challenge tra i 5 temi.

Confrontate i risultati del vostro programma con gli esempi di esecuzione e provate anche i casi proposti. Aprite il link «Soluzione →» dopo aver svolto l'esercizio. L'esercizio e i quattro extra in fondo sono fuori programma.

| # | File | Esercizio |
|---|---|---|
| Passi 1-12 | `riscaldamento.py` | Riscaldamento: classi, attributi e metodi passo per passo |
| 1 | `esame.py` | Un esame del libretto |
| 2 | `tessera_mensa.py` | La tessera della mensa |
| 3 | `libretto.py` | Il libretto: un oggetto che contiene oggetti |
| Challenge | a scelta | Mercati e finanza · Sport · Imprese e marketing · Salute e scienza · Caso e probabilità |

---

## Promemoria

`__init__` salva i dati negli attributi con `self.`. Il primo parametro di un metodo è `self`, che Python passa nella chiamata. `__repr__` definisce la stringa usata da `print`. Con `sorted(lista, key=funzione)` l'ordine dipende dal valore che la funzione restituisce per ogni elemento. Per un pagamento o un inserimento, il metodo restituisce `True` o `False`. Controllate il risultato con un `if`.

```python
class Studente:
    def __init__(self, nome: str, voti: list[int]) -> None:
        self.nome: str = nome                       # attributi
        self.voti: list[int] = voti
    def media(self) -> float:                       # metodo
        return sum(self.voti) / len(self.voti)
    def __repr__(self) -> str:                      # usato da print
        return f"{self.nome}: {self.media():.1f}"

def per_media(s: Studente) -> float:                # usata da sorted
    return s.media()

gruppo: list[Studente] = [Studente("Anna", [28, 30]),
                          Studente("Luca", [24, 26])]
for s in sorted(gruppo, key=per_media):
    print(s)                                        # Luca: 25.0 ...
```

---

## Riscaldamento (`riscaldamento.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-riscaldamento)

Svolgete i dodici passi in `riscaldamento.py`. Partite da una classe con due attributi e arrivate a uno scaffale con una lista di libri.

- Usate i type hints per attributi e metodi. Aggiungete i metodi in fondo alla classe.
- Tenete le classi dei primi passi per riusarle più avanti.
- Prima di eseguire il codice, prevedete l'output. Poi confrontatelo con quello atteso.
- Dopo avere svolto un passo, leggete «Come si fa» per seguire il codice riga per riga.

### Passo 1 — Definire una classe

- Definite `Libro` con `__init__(self, titolo: str, pagine: int) -> None`. Salvate i due valori negli attributi con `self.`.
- Create `l1 = Libro("Il nome della rosa", 512)`. Stampate i due attributi su righe separate.

```
Il nome della rosa
512
```

#### Come si fa — passo 1

```python
class Libro:
    """Un libro: titolo e numero di pagine."""

    def __init__(self, titolo: str, pagine: int) -> None:
        self.titolo: str = titolo      # attributo: resta nell'oggetto
        self.pagine: int = pagine

l1: Libro = Libro("Il nome della rosa", 512)   # qui parte __init__
print(l1.titolo)                 # oggetto.attributo
print(l1.pagine)
```

- `class Libro:` definisce la classe. Gli oggetti vengono creati quando chiamate la classe.
- Con `Libro("Il nome della rosa", 512)` Python chiama `__init__`. Il nuovo oggetto va in `self`, gli argomenti in `titolo` e `pagine`.
- `self.titolo = titolo` salva il valore del parametro nell'oggetto. Alla fine di `__init__` il parametro cessa di esistere.
- Con `l1.titolo` leggete l'attributo scrivendo il nome dell'oggetto, un punto e il nome dell'attributo.

### Passo 2 — Due oggetti

- Create il secondo libro con `l2 = Libro("Se questo è un uomo", 208)`.
- Aggiornate le pagine del secondo libro con `l2.pagine = 210`.
- Stampate titolo e pagine di entrambi i libri. Verificate i dati di `l1`.
- Provate `print(l1)` per vedere la stampa predefinita. La cambierete al passo 5.

```
Il nome della rosa 512
Se questo è un uomo 210
```

#### Come si fa — passo 2

```python
l2: Libro = Libro("Se questo è un uomo", 208)   # un altro oggetto
l2.pagine = 210                  # cambia solo l'attributo di l2
print(l1.titolo, l1.pagine)      # l1 è rimasto com'era
print(l2.titolo, l2.pagine)
# print(l1)      # <__main__.Libro object at 0x...>
```

- Ogni oggetto della classe ha i propri attributi.
- Dopo `l2.pagine = 210`, `l2` ha il nuovo valore e `l1.pagine` vale ancora 512.
- Per leggere o assegnare un attributo, scrivete prima il nome dell'oggetto e il punto.
- Per ora `print(l1)` mostra il nome della classe e l'indirizzo in memoria.

### Passo 3 — Un metodo senza argomenti

- In `Libro` aggiungete `lungo(self) -> bool`. Il metodo restituisce `True` se il libro supera le 300 pagine.
- Chiamate `l1.lungo()` e `l2.lungo()` e stampate i risultati.

```
True
False
```

#### Come si fa — passo 3

```python
class Libro:
    # ... __init__ come al passo 1 ...

    def lungo(self) -> bool:         # dentro la classe, indentato
        """Vero se il libro ha più di 300 pagine."""
        return self.pagine > 300     # le pagine di QUESTO libro

print(l1.lungo())                # self = l1: 512 > 300
print(l2.lungo())                # self = l2: 210 > 300
```

- Un metodo è una funzione definita nella classe con `self` come primo parametro.
- Quando scrivete `l1.lungo()`, Python passa a `self` l'oggetto prima del punto.
- Il valore di `self.pagine` dipende dall'oggetto. Per `l1` vale 512 e per `l2` vale 210.
- Scrivete il metodo sotto `__init__`, dentro la classe. Rieseguite il file per usarlo con `l1` e `l2`.

### Passo 4 — Un metodo con un argomento

- Aggiungete `ore(self, pagine_all_ora: float) -> float`. Dividete le pagine del libro per quelle lette in un'ora.
- Stampate le ore con un decimale. Usate 40 pagine all'ora per entrambi i libri e poi 60 per il secondo.

```
Il nome della rosa: 12.8 ore
Se questo è un uomo: 5.2 ore
Se questo è un uomo: 3.5 ore
```

#### Come si fa — passo 4

```python
    def ore(self, pagine_all_ora: float) -> float:
        """Ore di lettura, leggendo pagine_all_ora pagine all'ora."""
        return self.pagine / pagine_all_ora   # attributo / parametro

print(f"{l1.titolo}: {l1.ore(40):.1f} ore")   # 512 / 40
print(f"{l2.titolo}: {l2.ore(40):.1f} ore")   # 210 / 40
print(f"{l2.titolo}: {l2.ore(60):.1f} ore")   # 210 / 60
```

- Il metodo dichiara `self` e `pagine_all_ora`. Passate solo la velocità di lettura perché Python passa `self`.
- Il calcolo usa l'attributo `self.pagine` e il parametro `pagine_all_ora`.
- Per lo stesso libro, il risultato cambia al variare della velocità di lettura.
- La chiamata `l1.ore()` dà `TypeError` perché manca `pagine_all_ora`.

### Passo 5 — Stampare con __repr__

- Definite `__repr__(self) -> str` e fate restituire titolo e pagine nel formato dell'output.
- Stampate `l1` e `l2` con `print`.

```
Il nome della rosa (512 pagine)
Se questo è un uomo (210 pagine)
```

#### Come si fa — passo 5

```python
    def __repr__(self) -> str:
        return f"{self.titolo} ({self.pagine} pagine)"   # restituisce

print(l1)        # print chiama l1.__repr__() e stampa la stringa
print(l2)
```

- Python riconosce il nome `__repr__`, con due trattini bassi per lato.
- `print` chiama il metodo anche quando stampate una lista di oggetti.
- La stringa va *restituita* al chiamante con `return`.
- Con `__repr__`, il `print(l1)` del passo 2 mostra il titolo e le pagine.

### Passo 6 — Il segnalibro

- In `__init__` di `Libro` aggiungete `self.lette: int = 0`: all'inizio nessuna pagina è stata letta.
- Scrivete `leggi(self, quante: int)`, che aumenta `lette`, e `mancanti(self) -> int`, che restituisce le pagine ancora da leggere.
- Leggete 50 e poi 70 pagine di `l2` e stampate pagine lette e mancanti.

```
Lette 120, mancano 90
```

#### Come si fa — passo 6

```python
    def __init__(self, titolo: str, pagine: int) -> None:
        self.titolo: str = titolo
        self.pagine: int = pagine
        self.lette: int = 0              # non arriva da un parametro

    def mancanti(self) -> int:
        """Pagine ancora da leggere."""
        return self.pagine - self.lette

    def leggi(self, quante: int) -> None:
        """Sposta il segnalibro avanti di quante pagine."""
        self.lette += quante             # modifica l'oggetto

l2.leggi(50)                     # lette = 50
l2.leggi(70)                     # lette = 120
print(f"Lette {l2.lette}, mancano {l2.mancanti()}")
```

- Ogni libro nuovo parte con `lette` uguale a 0, anche se non lo passate a `Libro(...)`.
- `leggi` non restituisce niente: cambia il valore di `self.lette`.
- La seconda chiamata parte da 50, il valore lasciato dalla prima: l'attributo resta nell'oggetto.
- `mancanti` calcola il risultato dagli attributi, senza salvarlo.

### Passo 7 — Controllare una lettura

- Modificate `leggi` in `leggi(self, quante: int) -> bool`: se con quelle pagine si andrebbe oltre la fine del libro, restituisce `False` e non cambia `lette`; altrimenti aggiorna `lette` e restituisce `True`.
- Su `l2` stampate il risultato di una lettura di 80 pagine e poi di 20, e di nuovo lette e mancanti.

```
True
False
Lette 200, mancano 10
```

#### Come si fa — passo 7

```python
    def leggi(self, quante: int) -> bool:
        """Sposta il segnalibro; False se si andrebbe oltre la fine."""
        if self.lette + quante > self.pagine:
            return False                 # esce subito: lette non cambia
        self.lette += quante
        return True

print(l2.leggi(80))              # 120 + 80 = 200: si può
print(l2.leggi(20))              # 200 + 20 = 220 > 210: no
print(f"Lette {l2.lette}, mancano {l2.mancanti()}")
```

- Il metodo cambia l'oggetto solo se la lettura è possibile, e restituisce l'esito.
- Il primo `return` termina il metodo: se si va oltre la fine, l'aggiornamento non viene eseguito.
- Le chiamate del passo 6 funzionano ancora: il valore restituito si può anche ignorare.
- Chi chiama può usare l'esito in un `if`: `if l2.leggi(20): ... else: ...`. Gli esercizi 2 e 3 usano lo stesso schema.

### Passo 8 — Una lista di libri

- Inserite in `libri` Il nome della rosa (512), Se questo è un uomo (210) e Il barone rampante (288).
- Scorrete la lista, stampate ogni libro e sommate le pagine. Stampate il totale a fine ciclo.

```
Il nome della rosa (512 pagine)
Se questo è un uomo (210 pagine)
Il barone rampante (288 pagine)
Pagine in tutto: 1010
```

#### Come si fa — passo 8

```python
libri: list[Libro] = [Libro("Il nome della rosa", 512),
                      Libro("Se questo è un uomo", 210),
                      Libro("Il barone rampante", 288)]
totale: int = 0
for libro in libri:              # libro è un oggetto Libro
    print(libro)                 # usa __repr__
    totale += libro.pagine       # attributo dell'oggetto corrente
print(f"Pagine in tutto: {totale}")
```

- Il tipo `list[Libro]` indica una lista di oggetti della classe Libro.
- A ogni giro `libro` indica l'oggetto corrente, di cui potete usare attributi e metodi.
- Come per una lista di numeri, aggiornate l'accumulatore a ogni giro aggiungendo `libro.pagine`.
- Potete creare i libri direttamente tra le parentesi quadre della lista.

### Passo 9 — Il libro con più pagine

- Partite dal primo libro e tenete quello con più pagine a ogni giro. Alla fine stampatelo.
- Contate i libri *non* lunghi con `lungo()`.

```
Il più lungo: Il nome della rosa (512 pagine)
Libri corti: 2
```

#### Come si fa — passo 9

```python
piu_lungo: Libro = libri[0]              # il primo, per cominciare
for libro in libri:
    if libro.pagine > piu_lungo.pagine:  # confronto gli attributi
        piu_lungo = libro                # tengo l'oggetto intero
print(f"Il più lungo: {piu_lungo}")

corti: int = 0
for libro in libri:
    if not libro.lungo():                # metodo nella condizione
        corti += 1
print(f"Libri corti: {corti}")
```

- Confrontate `libro.pagine` con le pagine del libro scelto finora. Conservate il libro per stamparne anche il titolo.
- Per trovare il massimo, confrontate le pagine nel ciclo. `max(libri)` richiederebbe un confronto tra libri.
- Usate il risultato di tipo `bool` direttamente nell'`if`, con `not` se volete negarlo.
- `piu_lungo` e `libri[0]` indicano lo stesso libro.

### Passo 10 — Libri in uno scaffale

- Definite `Scaffale` con un nome e una lista `libri` inizialmente vuota.
- Scrivete i metodi `aggiungi(self, libro: Libro) -> None` e `pagine_totali(self) -> int`.
- Create lo scaffale `Romanzi` e inserite in un ciclo i tre libri del passo 8. Stampate il numero di libri e il totale delle pagine.

```
3
1010
```

#### Come si fa — passo 10

```python
class Scaffale:
    """Uno scaffale contiene una lista di libri."""

    def __init__(self, nome: str) -> None:
        self.nome: str = nome
        self.libri: list[Libro] = []     # vuota all'inizio

    def aggiungi(self, libro: Libro) -> None:
        self.libri.append(libro)         # append sulla lista dell'oggetto

    def pagine_totali(self) -> int:
        totale: int = 0
        for libro in self.libri:         # i libri di QUESTO scaffale
            totale += libro.pagine
        return totale

sc: Scaffale = Scaffale("Romanzi")
for libro in libri:
    sc.aggiungi(libro)
print(len(sc.libri))
print(sc.pagine_totali())
```

- Lo scaffale *ha* una lista di libri. È un esempio di composizione.
- In `__init__` create una lista vuota per ogni scaffale.
- Spostate il ciclo del passo 8 nel metodo e fatelo scorrere su `self.libri`.
- Nell'esercizio 3 userete lo stesso schema per gli esami del libretto.

### Passo 11 — Cercare per titolo

- In `Scaffale` definite `cerca(self, titolo: str) -> Libro | None`. Restituite il libro richiesto o `None` se manca.
- Cercate `"Il barone rampante"` e `"Pinocchio"` e stampate i risultati.

```
Il barone rampante (288 pagine)
None
```

#### Come si fa — passo 11

```python
    def cerca(self, titolo: str) -> Libro | None:
        """Restituisce il libro con quel titolo, oppure None."""
        for libro in self.libri:
            if libro.titolo == titolo:
                return libro             # trovato: esce subito
        return None                      # finito il ciclo: non c'è

print(sc.cerca("Il barone rampante"))
print(sc.cerca("Pinocchio"))
```

- Il type hint `Libro | None` indica che il risultato può essere un libro *oppure* `None`.
- Il `return` nel ciclo restituisce il libro trovato e termina la ricerca.
- Scrivete `return None` *dopo* il ciclo. Un `else` nel ciclo fermerebbe la ricerca al primo titolo diverso.
- Se la ricerca dà `None`, una chiamata come `sc.cerca("Pinocchio").ore(40)` dà `AttributeError`.

### Passo 12 — Niente doppioni

- Modificate `aggiungi` in `aggiungi(self, libro: Libro) -> bool`: con `cerca` controllate se un libro con lo stesso titolo è già sullo scaffale. In quel caso restituite `False` senza aggiungerlo; altrimenti aggiungetelo e restituite `True`.
- Aggiungete a `Scaffale` un `__repr__` con nome e numero di libri.
- Provate ad aggiungere I promessi sposi (720 pagine) e di nuovo Il barone rampante (288), stampando gli esiti, poi stampate lo scaffale.

```
True
False
Scaffale Romanzi: 4 libri
```

#### Come si fa — passo 12

```python
    def aggiungi(self, libro: Libro) -> bool:
        """Mette il libro sullo scaffale; False se c'è già."""
        if self.cerca(libro.titolo) is not None:   # già presente
            return False
        self.libri.append(libro)
        return True

    def __repr__(self) -> str:
        return f"Scaffale {self.nome}: {len(self.libri)} libri"

print(sc.aggiungi(Libro("I promessi sposi", 720)))     # nuovo
print(sc.aggiungi(Libro("Il barone rampante", 288)))   # c'è già
print(sc)
```

- Un metodo della classe ne chiama un altro con `self.`: qui `aggiungi` usa `self.cerca`.
- `is not None` controlla che `cerca` abbia trovato un libro.
- Il secondo Barone rampante è un oggetto nuovo, ma ha lo stesso titolo: per lo scaffale è un doppione.
- È lo schema di `aggiungi` nell'esercizio 3 e nelle challenge.

---

## Esercizio 1 — Un esame del libretto (`esame.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-esame)
**Consegna**

1. Definite `Esame`. In `__init__(self, nome: str, cfu: int, voto: int)` salvate i tre valori negli attributi.
2. Scrivete `punti(self) -> int` e restituite il prodotto del voto per i crediti.
3. Mettete in una lista Analisi 1 (12 CFU, 26), Statistica 1 (9 CFU, 29) e Informatica (6 CFU, 30).
4. In un ciclo stampate gli attributi di ogni esame e sommate crediti e punti. Stampate i CFU totali e la media ponderata con due decimali.

**Esempio di esecuzione**

```
Analisi 1: 26 (12 CFU)
Statistica 1: 29 (9 CFU)
Informatica: 30 (6 CFU)
CFU: 27, media ponderata: 27.89
```

**Provate anche**

- Inserite `Esame("Algebra lineare", 9, 24)` e verificate `CFU: 36, media ponderata: 26.92`.
- Prima del ciclo, assegnate `esami[0].voto = 28`. Verificate `Analisi 1: 28 (12 CFU)` e `media ponderata: 28.78`.
- `print(esami[0])` mostra `<__main__.Esame object at 0x...>`. Nell'esercizio 2 userete `__repr__`.

---

## Esercizio 2 — La tessera della mensa (`tessera_mensa.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-tessera_mensa)
**Consegna**

1. Definite `Tessera` con gli attributi per titolare e saldo.
2. Scrivete `ricarica(self, importo: float) -> bool` e `paga(self, prezzo: float) -> bool`. Per importi non positivi o saldo insufficiente lasciate il saldo com'è e restituite `False`. Altrimenti aggiornate il saldo e restituite `True`.
3. Scrivete `__repr__` per restituire titolare e saldo nel formato dell'esempio.
4. Create la tessera di Anna Rossi con 10 EUR. In un ciclo provate tre pasti da 4.50 EUR. Se `paga` dà `True`, stampate il pagamento. Altrimenti stampate il saldo con due decimali. Ricaricate 20 EUR e stampate la tessera.

**Esempio di esecuzione**

```
Tessera di Anna Rossi: 10.00 EUR
Pagato 4.50 EUR, restano 5.50
Pagato 4.50 EUR, restano 1.00
Saldo insufficiente: 1.00
Tessera di Anna Rossi: 21.00 EUR
```

**Provate anche**

- Partite da `15.0`. Riuscite a pagare tre pasti e ottenete `Tessera di Anna Rossi: 21.50 EUR`.
- Alla fine provate `print(tessera.paga(21.0))`. Ottenete `True` e il saldo va a `0.00 EUR`.
- Provate `print(tessera.ricarica(0))`. Ottenete `False` e il saldo resta uguale.

---

## Esercizio 3 — Il libretto degli esami (`libretto.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-libretto)
**Consegna**

1. Usate la classe `Esame` dell'esercizio 1 e definite `__repr__` nel formato dell'esempio.
2. Definite `Libretto` con il nome dello studente e una lista `esami` inizialmente vuota (composizione).
3. Scrivete `cerca(self, nome: str) -> Esame | None` per restituire l'esame oppure `None`. In `aggiungi(self, esame: Esame) -> bool` usate `cerca`. Restituite `False` se l'esame è già presente. Altrimenti inseritelo e restituite `True`.
4. Calcolate la media ponderata con `media(self) -> float`. Inserite i tre esami dell'esercizio 1 e riprovate con Informatica (28). Se `aggiungi` restituisce `False`, stampate il messaggio. Cercate Statistica 1 e stampate il numero di esami e la media.

![Il libretto contiene una lista di oggetti Esame](../../presentazioni/img/L05_libretto.svg)

**Esempio di esecuzione**

```
Informatica è già nel libretto
Statistica 1: 29 (9 CFU)
Esami: 3, media ponderata 27.89
```

**Provate anche**

- Verificate che `print(lib.cerca("Algebra"))` stampi `None`.
- Inserite `Esame("Algebra lineare", 9, 24)`. Verificate `Esami: 4, media ponderata 26.92`.
- `Libretto("Marco").media()` dà `ZeroDivisionError` perché la lista è vuota.

---

## Challenge a scelta

Scegliete un tema. Le cinque challenge hanno la stessa difficoltà e richiedono gli stessi strumenti. Ogni tema ha dati propri e prosegue nei laboratori successivi.

| Tema | Challenge | File |
|---|---|---|
| Mercati e finanza | Il portafoglio a oggetti | `ch_mercati.py` |
| Sport | Il campionato a oggetti | `ch_sport.py` |
| Imprese e marketing | Il negozio online a oggetti | `ch_negozio.py` |
| Salute e scienza | Lo studio clinico a oggetti | `ch_salute.py` |
| Caso e probabilità | Il tavolo da gioco a oggetti | `ch_probabilita.py` |

**Consegna comune**

- Definite una classe per l'elemento del tema. In `__init__` salvate i dati in attributi con type hints. Fate restituire a `valido()` `False` per dati non validi e `True` negli altri casi.
- Scrivete due metodi di calcolo e `__repr__` per la stampa. Definite una funzione che restituisca il valore da usare come `key` in `sorted`.
- Definite una classe con una lista di oggetti della prima classe (composizione). `aggiungi` inserisce solo oggetti validi e restituisce `True` o `False`. `cerca` restituisce l'oggetto o `None`. Aggiungete un metodo per calcolare una statistica su tutti gli oggetti.
- In un ciclo create gli oggetti dai dati della consegna e inseriteli nel contenitore. Se `aggiungi` restituisce `False`, stampate un messaggio con il nome dell'elemento scartato.
- Usate `sorted(..., key=...)` per stampare gli oggetti in ordine. Stampate due ricerche, una con esito positivo e una senza risultati, e la statistica.

---

### Challenge · Mercati e finanza — Il portafoglio (`ch_mercati.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_mercati)
**Consegna**

1. Definite `Titolo` con sigla, numero di azioni e prezzi di chiusura. `valido()` restituisce `False` con meno di due prezzi o con un numero di azioni o un prezzo non positivo.
2. Calcolate con `rendimento()` il rendimento dal primo all'ultimo prezzo e con `valore()` le azioni per l'ultimo prezzo. Fate restituire il rendimento a `per_rendimento(titolo)`.
3. Definite `Portafoglio` con titolare e lista di titoli. Scrivete `aggiungi` per i soli titoli validi (restituisce `True` o `False`), `cerca(sigla)` e `valore_totale()`.
4. Create il portafoglio di Giulia con i dati in tabella. Per MIB stampate `MIB: azioni o prezzi non validi`. Stampate i titoli per rendimento decrescente (`sorted` con `key` e `reverse=True`), le ricerche di `BANK` e `MIB` e il valore totale.

| Titolo, azioni | Prezzi 01/12 – 04/12 |
|---|---|
| ENRG, 20 | 24.10, 24.60, 25.30, 25.10 |
| BANK, 50 | 12.40, 12.20, 12.70, 12.90 |
| TECH, 10 | 48.00, 49.20, 50.40, 51.20 |
| MIB, 0 | 33.50, 33.90, 34.20, 34.10 |

**Esempio di esecuzione**

```
MIB: azioni o prezzi non validi
TECH: valore 512.00, rendimento 6.7%
ENRG: valore 502.00, rendimento 4.1%
BANK: valore 645.00, rendimento 4.0%
BANK: valore 645.00, rendimento 4.0%
None
Valore totale: 1659.00
```

**Provate anche**

- Provate MIB con 5 azioni → `MIB: valore 170.50, rendimento 1.8%` in fondo, `Valore totale: 1829.50`.
- Usate 40 azioni per ENRG → `ENRG: valore 1004.00, rendimento 4.1%`, `Valore totale: 2161.00`.
- Eseguite `print(port.cerca("ENRG").rendimento() < port.cerca("TECH").rendimento())` → `True`.

---

### Challenge · Sport — Il campionato (`ch_sport.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_sport)
**Consegna**

1. Definite `Pilota` con nome, scuderia e tempi sul giro. `valido()` restituisce `False` se la lista è vuota o contiene un tempo non positivo.
2. Scrivete `media()` e `migliore()` per calcolare il tempo medio e il minimo. Usate `per_media(pilota)` per ordinare dal tempo medio più basso.
3. Definite `Gara` con circuito e lista di piloti. Scrivete `aggiungi` per i soli piloti validi (restituisce `True` o `False`), `cerca(nome)` e `giro_veloce()` per il minimo fra tutti i tempi.
4. Create la gara di Monza con i dati in tabella. Per il dato non valido stampate `Neri: tempi non validi`. Stampate la classifica, le ricerche di `Lanza` e `Neri` e il giro più veloce.

| Pilota, scuderia | Tempi dei giri 1-3 |
|---|---|
| Ferri, Scuderia Rossa | 92.4, 92.1, 92.6 |
| Lanza, Scuderia Rossa | 92.9, 92.7, 92.5 |
| Moro, Scuderia Blu | 93.1, 92.8, 92.3 |
| Neri, Scuderia Blu | 93.6, 93.0, 0.0 |

**Esempio di esecuzione**

```
Neri: tempi non validi
Ferri: media 92.37, migliore 92.10
Lanza: media 92.70, migliore 92.50
Moro: media 92.73, migliore 92.30
Lanza: media 92.70, migliore 92.50
None
Giro più veloce: 92.10
```

**Provate anche**

- Con `93.4` al terzo giro ottenete in fondo `Neri: media 93.33, migliore 93.00`.
- Con `91.9` al terzo giro, Moro precede Lanza. Verificate `Giro più veloce: 91.90`.
- Eseguite `print(gara.cerca("Ferri").media() < gara.cerca("Moro").media())` → `True`.

---

### Challenge · Imprese e marketing — Il negozio online (`ch_negozio.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_negozio)
**Consegna**

1. Definite `Prodotto` con nome, prezzo e vendite settimanali in pezzi. `valido()` restituisce `False` per prezzo non positivo, vendite negative o lista vuota.
2. Scrivete `pezzi()` per sommare le vendite e `fatturato()` per moltiplicare il prezzo per i pezzi. Fate restituire il fatturato a `per_fatturato(prodotto)`.
3. Definite `Negozio` con nome e lista di prodotti. Scrivete `aggiungi` per i soli prodotti validi (restituisce `True` o `False`), `cerca(nome)` e `fatturato_totale()`.
4. Create il negozio con i dati in tabella. Per il dato non valido stampate `lampada: prezzo o vendite non validi`. Stampate i prodotti per fatturato decrescente (`sorted` con `key` e `reverse=True`), le ricerche di `cuffie` e `lampada` e il fatturato totale.

| Prodotto, prezzo | Vendite settimana 1-3 |
|---|---|
| zaino, 39.90 | 3, 5, 4 |
| borraccia, 14.50 | 10, 8, 12 |
| quaderno, 3.20 | 30, 25, 30 |
| cuffie, 59.00 | 2, 4, 2 |
| lampada, 24.90 | 2, −1, 3 |

**Esempio di esecuzione**

```
lampada: prezzo o vendite non validi
zaino: 12 pezzi, fatturato 478.80
cuffie: 8 pezzi, fatturato 472.00
borraccia: 30 pezzi, fatturato 435.00
quaderno: 85 pezzi, fatturato 272.00
cuffie: 8 pezzi, fatturato 472.00
None
Fatturato totale: 1657.80
```

**Provate anche**

- Provate vendite `[2, 1, 3]` → `lampada: 6 pezzi, fatturato 149.40` in fondo, `Fatturato totale: 1807.20`.
- Con le cuffie a `49.00`, trovate `cuffie: 8 pezzi, fatturato 392.00` dopo la borraccia.
- Eseguite `print(negozio.cerca("quaderno").fatturato() < negozio.cerca("zaino").fatturato())` → `True`.

---

### Challenge · Salute e scienza — Lo studio clinico (`ch_salute.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_salute)
**Consegna**

1. Definite `Paziente` con codice, gruppo e pressioni sistoliche delle visite. `valido()` restituisce `False` con meno di due misure o una misura fuori da 60–250 mmHg.
2. In `variazione()` sottraete la prima misura dall'ultima. `migliorato()` indica se il calo è di almeno 10 mmHg. Usate la variazione restituita da `per_variazione(paziente)` per mettere prima chi è sceso di più.
3. Definite `Studio` con nome e lista di pazienti. Scrivete `aggiungi` per i soli pazienti validi (restituisce `True` o `False`), `cerca(codice)` e `quota_migliorati()`.
4. Create lo studio con i dati in tabella. Per il dato non valido stampate `P05: misure non valide`. Stampate i pazienti in ordine, le ricerche di `P02` e `P05` e la quota di migliorati.

| Paziente, gruppo | Misure (mmHg) |
|---|---|
| P01, trattamento | 152, 146, 138 |
| P02, controllo | 148, 147, 145 |
| P03, trattamento | 160, 151, 149 |
| P04, controllo | 155, 150, 144 |
| P05, trattamento | 145, 0, 139 |

**Esempio di esecuzione**

```
P05: misure non valide
P01 (trattamento): variazione -14.0 mmHg
P03 (trattamento): variazione -11.0 mmHg
P04 (controllo): variazione -11.0 mmHg
P02 (controllo): variazione -3.0 mmHg
P02 (controllo): variazione -3.0 mmHg
None
Migliorati: 75.0%
```

**Provate anche**

- Con `141` alla seconda visita, `P05 (trattamento): variazione -6.0 mmHg` precede P02. Verificate `Migliorati: 60.0%`.
- Eseguite `print(studio.cerca("P03").migliorato())` → `True`.
- Eseguite `print(studio.cerca("P01").variazione() < studio.cerca("P02").variazione())` → `True`.

---

### Challenge · Caso e probabilità — Il tavolo da gioco (`ch_probabilita.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_probabilita)
**Consegna**

1. Definite `Dado` con colore e risultati dei lanci registrati a mano. `valido()` restituisce `False` se la lista è vuota o contiene un valore fuori da 1–6.
2. Scrivete `media()` e calcolate con `quota(faccia)` la frequenza relativa della faccia. Fate restituire la media a `per_media_dado(dado)`.
3. Definite `Tavolo` con nome e lista di dadi. Scrivete `aggiungi` per i soli dadi validi (restituisce `True` o `False`), `cerca(colore)` e `media_generale()` per la media di tutti i lanci.
4. Create il tavolo con i dati in tabella. Per il dato non valido stampate `bianco: lanci non validi`. Stampate i dadi per media decrescente (`reverse=True`) con la quota di 6, le ricerche di `blu` e `bianco` e la media generale.

| Dado | Lanci |
|---|---|
| rosso | 4, 6, 1, 6, 3, 6 |
| blu | 2, 5, 3, 1, 4, 6 |
| verde | 6, 2, 5, 3, 3, 1 |
| bianco | 1, 4, 7, 2, 5, 3 |

**Esempio di esecuzione**

```
bianco: lanci non validi
rosso: media 4.33, quota di 6: 50.0%
blu: media 3.50, quota di 6: 16.7%
verde: media 3.33, quota di 6: 16.7%
blu: media 3.50, quota di 6: 16.7%
None
Media di tutti i lanci: 3.72
```

**Provate anche**

- Con `6` al terzo lancio, `bianco: media 3.50, quota di 6: 16.7%` segue il blu. Verificate `Media di tutti i lanci: 3.67`.
- Eseguite `print(tavolo.cerca("verde").quota(3))` → `0.3333333333333333`.
- Eseguite `print(tavolo.cerca("verde").media() < tavolo.cerca("rosso").media())` → `True`.

---

---

## Domande di verifica

1. Che cosa definisce la classe `Esame` e che cosa crea la chiamata `Esame("Analisi 1", 12, 26)`? Quanti oggetti crea `esame.py`?
2. Chi passa `self` quando chiamate `e.punti()`? Quale oggetto riceve il metodo?
3. Perché `print(esami[0])` mostra `<__main__.Esame object at 0x...>` prima di definire `__repr__`?
4. Che valore restituisce la funzione passata a `key=`? Come lo usa `sorted`?
5. Il libretto contiene esami. Fate un altro esempio di composizione tra oggetti.

---


## Approfondimenti — fuori programma

> Questa parte non fa parte del programma d'esame.

### Esercizio fuori programma — La graduatoria Erasmus (`erasmus.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-erasmus)
**Consegna**

1. Definite una classe `Candidato` con nome, media e CFU sostenuti, e un `__str__` come nell'esempio.
2. Aggiungete `__eq__`: due candidati sono a pari merito se hanno la stessa media e gli stessi CFU. Se l'altro oggetto non è un `Candidato` restituite `NotImplemented`.
3. Aggiungete `__lt__`: viene prima chi ha la media più alta e, a parità di media, chi ha più CFU.
4. Ordinate i candidati con `sorted`, stampate la graduatoria numerata con `enumerate` e controllate con `==` se il primo e il secondo, e il terzo e il quarto, sono a pari merito.

| Candidato | Media, CFU |
|---|---|
| Luca | 27.4, 90 |
| Sara | 28.1, 84 |
| Paolo | 27.4, 102 |
| Elena | 26.9, 120 |
| Davide | 28.1, 84 |

**Esempio di esecuzione**

```
1. Sara (media 28.10, 84 CFU)
2. Davide (media 28.10, 84 CFU)
3. Paolo (media 27.40, 102 CFU)
4. Luca (media 27.40, 90 CFU)
5. Elena (media 26.90, 120 CFU)
Pari merito tra 1 e 2: True
Pari merito tra 3 e 4: False
```

**Provate anche**

- aggiungete `Candidato("Marta", 29.0, 60)` → `1. Marta (media 29.00, 60 CFU)`
- `print(classifica[0] == "Sara")` → `False`: una stringa non è un `Candidato`
- togliete `__lt__` → `TypeError: '<' not supported between instances of 'Candidato' and 'Candidato'`

---

### Domande ed esercizi fuori programma

**Domande**

1. In `segreteria.py` il contatore si aggiorna con `Ticket.emessi += 1`. Cosa succederebbe scrivendo `self.emessi += 1`?
2. Che differenza c'è tra `__str__` e `__repr__`? Quale usa `print(coda)` per gli elementi della lista?
3. In `erasmus.py`, perché `__lt__` confronta con `>` (`self.media > altro.media`)?
4. In `campione.py`, perché `media` è una `@property` e non un attributo calcolato una volta in `__init__`?
5. Un abbonamento studente è un abbonamento (ereditarietà): fate un altro esempio di ereditarietà.

**Esercizi extra**

Questi esercizi non si fanno in laboratorio: sono materiale in più per allenarsi a casa, nello stesso ordine di difficoltà. Sotto ogni consegna c'è la soluzione: provate prima da soli e guardatela solo alla fine, per confrontarla con la vostra.

---

### Extra 1 — La coda in segreteria (`segreteria.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-segreteria)

**Consegna**

1. Definite una classe `Ticket` con due attributi di classe: la tupla `SERVIZI = ("iscrizioni", "tasse", "esami")` e il contatore `emessi = 0`.
2. `__init__(self, servizio: str)` solleva `ValueError` se il servizio non è in `SERVIZI`; altrimenti aumenta `Ticket.emessi` di 1 e lo salva nell'attributo di istanza `numero`.
3. Aggiungete `__str__` (`Numero 1 (esami)`) e `__repr__` (`Ticket(1, 'esami')`).
4. Create i biglietti per esami, tasse, esami, iscrizioni, esami e metteteli in una lista. Stampate la lista, il primo biglietto, il numero di biglietti emessi e quanti ce ne sono per ogni servizio.

**Esempio di esecuzione**

```
[Ticket(1, 'esami'), Ticket(2, 'tasse'), Ticket(3, 'esami'), Ticket(4, 'iscrizioni'), Ticket(5, 'esami')]
Prossimo: Numero 1 (esami)
Biglietti emessi: 5
iscrizioni: 1
tasse: 1
esami: 3
```

**Provate anche**

- `Ticket("mensa")` → `ValueError: Servizio sconosciuto: mensa`, e `Ticket.emessi` resta 5
- `print(coda[3].numero, coda[3].emessi)` → `4 5`: l'attributo di classe si legge anche dall'oggetto
- togliete `__repr__`: la lista si stampa come `[<__main__.Ticket object at 0x...>, ...]`

**Soluzione**

```python
class Ticket:
    """Biglietto numerato per la coda della segreteria."""
    SERVIZI: tuple[str, ...] = ("iscrizioni", "tasse", "esami")
    emessi: int = 0                       # attributo di classe

    def __init__(self, servizio: str) -> None:
        if servizio not in Ticket.SERVIZI:
            raise ValueError(f"Servizio sconosciuto: {servizio}")
        Ticket.emessi += 1
        self.numero: int = Ticket.emessi  # attributo di istanza
        self.servizio: str = servizio

    def __str__(self) -> str:
        return f"Numero {self.numero} ({self.servizio})"

    def __repr__(self) -> str:
        return f"Ticket({self.numero}, '{self.servizio}')"

coda: list[Ticket] = []
for s in ["esami", "tasse", "esami", "iscrizioni", "esami"]:
    coda.append(Ticket(s))
print(coda)
print(f"Prossimo: {coda[0]}")
print(f"Biglietti emessi: {Ticket.emessi}")
for servizio in Ticket.SERVIZI:
    n: int = len([t for t in coda if t.servizio == servizio])
    print(f"{servizio}: {n}")
```

---

### Extra 2 — Un campione di misure (`campione.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-campione)

**Consegna**

1. Definite una classe `Campione` con un nome e una lista `_valori`, vuota all'inizio. L'underscore indica che la lista si usa solo dentro la classe.
2. Aggiungete il metodo `aggiungi(self, x: float)`.
3. Con `@property` definite `n` (numero di valori), `media` e `varianza` (campionaria, con divisore n − 1).
4. Create il campione `Altezze (cm)` con 172, 165, 180, 158, 175 e stampate n, media, varianza e deviazione standard (`** 0.5`) con due decimali. Poi provate ad assegnare `altezze.media = 175.0` in un `try` e catturate `AttributeError`.

**Esempio di esecuzione**

```
Altezze (cm): 5 valori
Media: 170.00, varianza: 74.50
Deviazione standard: 8.63
La media non si assegna: è calcolata dai valori
```

**Provate anche**

- aggiungete 190 → `6 valori`, `Media: 173.33, varianza: 126.27`
- `statistics.variance([172, 165, 180, 158, 175])` → `74.5`, come la vostra
- `print(altezze._valori)` funziona lo stesso: l'underscore è una convenzione, non un divieto

**Soluzione**

```python
class Campione:
    """Campione di misure numeriche."""

    def __init__(self, nome: str) -> None:
        self.nome: str = nome
        self._valori: list[float] = []   # uso interno

    def aggiungi(self, x: float) -> None:
        self._valori.append(x)

    @property
    def n(self) -> int:
        return len(self._valori)

    @property
    def media(self) -> float:
        return sum(self._valori) / self.n

    @property
    def varianza(self) -> float:
        """Varianza campionaria, con divisore n - 1."""
        m: float = self.media
        scarti: list[float] = [(x - m) ** 2 for x in self._valori]
        return sum(scarti) / (self.n - 1)

altezze: Campione = Campione("Altezze (cm)")
for x in [172, 165, 180, 158, 175]:
    altezze.aggiungi(x)
print(f"{altezze.nome}: {altezze.n} valori")
print(f"Media: {altezze.media:.2f}, varianza: {altezze.varianza:.2f}")
print(f"Deviazione standard: {altezze.varianza ** 0.5:.2f}")
try:
    altezze.media = 175.0
except AttributeError:
    print("La media non si assegna: è calcolata dai valori")
```

---

### Extra 3 — Abbonamenti ai mezzi pubblici (`abbonamenti.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-abbonamenti)

**Consegna**

1. Definite una classe `Abbonamento` con titolare e numero di mesi (da 1 a 12, altrimenti `ValueError`) e l'attributo di classe `PREZZO_MESE = 40.0`.
2. Aggiungete `prezzo(self) -> float` (prezzo al mese per mesi) e `__str__` come nell'esempio.
3. Definite la sottoclasse `AbbonamentoStudente(Abbonamento)` con la matricola in più e l'attributo di classe `SCONTO = 0.3`. Il suo `__init__` chiama `super().__init__(...)`; `prezzo` e `__str__` riusano quelli della classe madre con `super()`.
4. Mettete in una lista gli abbonamenti della tabella, stampateli e stampate l'incasso totale.

| Titolare | Abbonamento |
|---|---|
| Marco Bianchi | 12 mesi |
| Anna Rossi | 10 mesi, studente 2101234 |
| Luca Russo | 3 mesi, studente 2102345 |
| Elena Romano | 2 mesi |

**Esempio di esecuzione**

```
Marco Bianchi, 12 mesi: 480.00 EUR
Anna Rossi, 10 mesi: 280.00 EUR, matricola 2101234
Luca Russo, 3 mesi: 84.00 EUR, matricola 2102345
Elena Romano, 2 mesi: 80.00 EUR
Incasso: 924.00 EUR
```

**Provate anche**

- `AbbonamentoStudente("Sara Ferrari", 13, "2102890")` → `ValueError: Durata non valida: 13 mesi`: il controllo è ereditato
- prima della lista scrivete `AbbonamentoStudente.SCONTO = 0.5` → Anna `200.00 EUR`, Luca `60.00 EUR`, `Incasso: 820.00 EUR`
- contate gli abbonamenti studente con `isinstance(a, AbbonamentoStudente)` → `2`

**Soluzione**

```python
class Abbonamento:
    """Abbonamento ai mezzi pubblici, pagato a mesi."""
    PREZZO_MESE: float = 40.0

    def __init__(self, titolare: str, mesi: int) -> None:
        if mesi < 1 or mesi > 12:
            raise ValueError(f"Durata non valida: {mesi} mesi")
        self.titolare: str = titolare
        self.mesi: int = mesi

    def prezzo(self) -> float:
        return self.PREZZO_MESE * self.mesi

    def __str__(self) -> str:
        return (f"{self.titolare}, {self.mesi} mesi: "
                f"{self.prezzo():.2f} EUR")


class AbbonamentoStudente(Abbonamento):
    """Abbonamento scontato per chi ha una matricola."""
    SCONTO: float = 0.3

    def __init__(self, titolare: str, mesi: int,
                 matricola: str) -> None:
        super().__init__(titolare, mesi)
        self.matricola: str = matricola

    def prezzo(self) -> float:
        return super().prezzo() * (1 - self.SCONTO)

    def __str__(self) -> str:
        return f"{super().__str__()}, matricola {self.matricola}"

abbonamenti: list[Abbonamento] = [
    Abbonamento("Marco Bianchi", 12),
    AbbonamentoStudente("Anna Rossi", 10, "2101234"),
    AbbonamentoStudente("Luca Russo", 3, "2102345"),
    Abbonamento("Elena Romano", 2)]

for a in abbonamenti:
    print(a)

print(f"Incasso: {sum([a.prezzo() for a in abbonamenti]):.2f} EUR")
```

---

### Extra 4 — La biblioteca di dipartimento (`biblioteca.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-biblioteca)

**Consegna**

1. Definite una classe `Pubblicazione` con titolo e anno, l'attributo di classe `GIORNI = 30` (durata del prestito), un `__str__` come nell'esempio e un `__lt__` che ordina per anno.
2. Definite la sottoclasse `Rivista(Pubblicazione)`, che cambia solo `GIORNI = 7`. Nel `__str__` usate `self.GIORNI`: così ogni oggetto prende il valore della sua classe.
3. Definite una classe `Biblioteca` con una lista `_catalogo` e i metodi `aggiungi`, `cerca(self, parola: str)`, che restituisce le pubblicazioni con quella parola nel titolo (senza distinguere maiuscole e minuscole), e `in_ordine`, che restituisce il catalogo ordinato con `sorted`.
4. Inserite le pubblicazioni della tabella, stampate il catalogo in ordine e il numero di titoli che contengono `statistica`.

| Titolo | Tipo, anno |
|---|---|
| Statistica di base | libro, 2019 |
| Rivista di statistica applicata | rivista, 2024 |
| Probabilità e inferenza | libro, 2015 |
| Bollettino di demografia | rivista, 2023 |

**Esempio di esecuzione**

```
2015 Probabilità e inferenza: 30 giorni
2019 Statistica di base: 30 giorni
2023 Bollettino di demografia: 7 giorni
2024 Rivista di statistica applicata: 7 giorni
Titoli con 'statistica': 2
```

**Provate anche**

- aggiungete `Rivista("Statistica in medicina", 2021)` → compare `2021 Statistica in medicina: 7 giorni` e `Titoli con 'statistica': 3`
- `Rivista.GIORNI = 14` prima delle stampe → le riviste hanno 14 giorni, i libri restano a 30
- `bib.cerca("STATISTICA")` → gli stessi 2 risultati

**Soluzione**

```python
class Pubblicazione:
    """Un libro o una rivista della biblioteca."""
    GIORNI: int = 30                      # durata del prestito

    def __init__(self, titolo: str, anno: int) -> None:
        self.titolo: str = titolo
        self.anno: int = anno

    def __str__(self) -> str:
        return f"{self.anno} {self.titolo}: {self.GIORNI} giorni"

    def __lt__(self, altro: "Pubblicazione") -> bool:
        return self.anno < altro.anno


class Rivista(Pubblicazione):
    GIORNI: int = 7                       # le riviste durano meno


class Biblioteca:
    """Una biblioteca ha un catalogo di libri e riviste."""

    def __init__(self) -> None:
        self._catalogo: list[Pubblicazione] = []

    def aggiungi(self, p: Pubblicazione) -> None:
        self._catalogo.append(p)

    def cerca(self, parola: str) -> list[Pubblicazione]:
        return [p for p in self._catalogo
                if parola.lower() in p.titolo.lower()]

    def in_ordine(self) -> list[Pubblicazione]:
        return sorted(self._catalogo)

bib: Biblioteca = Biblioteca()
bib.aggiungi(Pubblicazione("Statistica di base", 2019))
bib.aggiungi(Rivista("Rivista di statistica applicata", 2024))
bib.aggiungi(Pubblicazione("Probabilità e inferenza", 2015))
bib.aggiungi(Rivista("Bollettino di demografia", 2023))
for p in bib.in_ordine():
    print(p)

print(f"Titoli con 'statistica': {len(bib.cerca('statistica'))}")
```
