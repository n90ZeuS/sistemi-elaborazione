# Laboratorio 5 — Classi e oggetti

**Prerequisiti:** lezioni T13 (Programmazione a oggetti).

Oggi ci sono solo esercizi, in ordine di difficoltà, su classi e oggetti. Per ogni esercizio create un file `.py` con il nome indicato: dentro definite le classi richieste, con type hints su attributi e metodi, e poi usatele sui dati della consegna stampando i risultati. Non serve `input()`: i dati sono già scritti nella consegna. Tutto il codice di un esercizio sta in un solo file. Alla fine c'è una challenge a scelta tra 5 temi: sceglietene uno.

Ogni esercizio ha la consegna, un esempio di esecuzione e alcuni casi da provare: il programma è corretto quando dà gli stessi risultati. Alla fine c'è una challenge a scelta tra 5 temi, che chiude il laboratorio. In fondo ci sono un esercizio e quattro extra fuori programma: non si fanno in laboratorio e non fanno parte del programma d'esame. Il link «Soluzione →» di ogni esercizio porta al codice: apritelo dopo averci provato. Le soluzioni sono online, nel file del codice del laboratorio: il link Â«Soluzione âÂ» accanto a ogni esercizio porta al suo codice.

| # | File | Esercizio |
|---|---|---|
| 1 | `esame.py` | Un esame del libretto |
| 2 | `tessera_mensa.py` | La tessera della mensa |
| 3 | `libretto.py` | Il libretto: un oggetto che contiene oggetti |
| Challenge | a scelta | Mercati e finanza · Sport · Imprese e marketing · Salute e scienza · Caso e probabilità |

---

## Promemoria

Gli strumenti che servono oggi. `__init__` riceve i dati e li salva negli attributi con `self.`; ogni metodo ha `self` come primo parametro, ma quando lo chiamate non lo scrivete. `__repr__` decide cosa stampa `print`. `sorted(lista, key=funzione)` ordina in base al valore che la funzione restituisce per ogni elemento. Se i dati non sono validi, `__init__` solleva un errore con `raise ValueError(...)`.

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

## Esercizio 1 — Un esame del libretto (`esame.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-esame)
**Consegna**

1. Definite una classe `Esame` con `__init__(self, nome: str, cfu: int, voto: int)` che salva i tre valori in tre attributi.
2. Aggiungete un metodo `punti(self) -> int` che restituisce il voto moltiplicato per i crediti.
3. Create una lista con tre esami: Analisi 1 (12 CFU, 26), Statistica 1 (9 CFU, 29), Informatica (6 CFU, 30).
4. Con un ciclo stampate ogni esame, usando gli attributi, e sommate crediti e punti. Alla fine stampate i CFU totali e la media ponderata con due decimali.

**Esempio di esecuzione**

```
Analisi 1: 26 (12 CFU)
Statistica 1: 29 (9 CFU)
Informatica: 30 (6 CFU)
CFU: 27, media ponderata: 27.89
```

**Provate anche**

- aggiungete `Esame("Algebra lineare", 9, 24)` → `CFU: 36, media ponderata: 26.92`
- prima del ciclo scrivete `esami[0].voto = 28` → `Analisi 1: 28 (12 CFU)`, `media ponderata: 28.78`
- `print(esami[0])` → `<__main__.Esame object at 0x...>`: per una stampa leggibile serve `__repr__` (esercizio 2)

---

## Esercizio 2 — La tessera della mensa (`tessera_mensa.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-tessera_mensa)
**Consegna**

1. Definite una classe `Tessera` con titolare e saldo. Se il saldo iniziale è negativo, `__init__` solleva `ValueError("Il saldo iniziale è negativo")`.
2. Aggiungete `ricarica(self, importo: float)`, che solleva `ValueError` se l'importo non è positivo, e `paga(self, prezzo: float)`, che solleva `ValueError` se il saldo non basta. Nel messaggio scrivete il saldo con due decimali.
3. Aggiungete `__repr__` che restituisce titolare e saldo, come nell'esempio.
4. Create la tessera di Anna Rossi con 10 EUR e provate a pagare tre pasti da 4.50 EUR, ognuno in un `try`. Poi ricaricate 20 EUR e stampate la tessera.

**Esempio di esecuzione**

```
Tessera di Anna Rossi: 10.00 EUR
Pagato 4.50 EUR, restano 5.50
Pagato 4.50 EUR, restano 1.00
Saldo insufficiente: 1.00
Tessera di Anna Rossi: 21.00 EUR
```

**Provate anche**

- saldo iniziale `15.0` → tre pagamenti riusciti e alla fine `Tessera di Anna Rossi: 21.50 EUR`
- `Tessera("Marco Bianchi", -5.0)` → `ValueError: Il saldo iniziale è negativo`
- `tessera.ricarica(0)` → `ValueError: La ricarica deve essere positiva`

---

## Esercizio 3 — Il libretto: un oggetto che contiene oggetti (`libretto.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-libretto)
**Consegna**

1. Riprendete la classe `Esame` dell'esercizio 1 e aggiungete `__repr__` come nell'esempio.
2. Definite una classe `Libretto` con il nome dello studente e una lista `esami`, vuota all'inizio: il libretto contiene degli esami (composizione).
3. Aggiungete `cerca(self, nome: str) -> Esame | None`, che restituisce l'esame con quel nome oppure `None`, e `aggiungi(self, esame: Esame)`, che usa `cerca` e solleva `ValueError` se l'esame è già presente.
4. Aggiungete `media(self) -> float` con la media ponderata. Inserite i tre esami dell'esercizio 1, provate a inserire di nuovo Informatica (con 28) in un `try`, cercate Statistica 1 e stampate numero di esami e media.

![Il libretto contiene una lista di oggetti Esame](../../presentazioni/img/L05_libretto.svg)

**Esempio di esecuzione**

```
Informatica è già nel libretto
Statistica 1: 29 (9 CFU)
Esami: 3, media ponderata 27.89
```

**Provate anche**

- `print(lib.cerca("Algebra"))` → `None`
- aggiungete `Esame("Algebra lineare", 9, 24)` → `Esami: 4, media ponderata 26.92`
- `Libretto("Marco").media()` → `ZeroDivisionError`: un libretto vuoto non ha media

---

## Challenge a scelta

Scegliete un tema. Le cinque challenge hanno la stessa difficoltà e usano gli stessi strumenti: cambiano la storia e i dati. Ogni tema continua nei laboratori successivi.

| Tema | Challenge | File |
|---|---|---|
| Mercati e finanza | Il portafoglio a oggetti | `ch_mercati.py` |
| Sport | Il campionato a oggetti | `ch_sport.py` |
| Imprese e marketing | Il negozio online a oggetti | `ch_negozio.py` |
| Salute e scienza | Lo studio clinico a oggetti | `ch_salute.py` |
| Caso e probabilità | Il tavolo da gioco a oggetti | `ch_probabilita.py` |

**Tutte le challenge chiedono:**

- Definite una classe per l'elemento del tema. `__init__` riceve i dati e li controlla: se non sono validi solleva `ValueError` con un messaggio che contiene il nome dell'elemento; altrimenti li salva in attributi con type hints.
- La classe ha due metodi che calcolano qualcosa dai dati, un `__repr__` per la stampa e una piccola funzione che restituisce il valore da usare come `key` di `sorted`.
- Definite una classe contenitore che ha come attributo una lista di oggetti della prima classe (composizione), con i metodi `aggiungi`, `cerca` (restituisce l'oggetto oppure `None`) e un metodo che calcola una statistica su tutti gli oggetti.
- Create gli oggetti con i dati della consegna in un ciclo e aggiungeteli al contenitore. Uno dei dati è sbagliato: catturate il `ValueError` con `try/except` e stampatene il messaggio.
- Stampate gli oggetti in ordine con `sorted(..., key=...)`, il risultato di due ricerche (una riuscita e una no) e la statistica.

---

### Challenge · Mercati e finanza — Il portafoglio a oggetti (`ch_mercati.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_mercati)
**Consegna**

1. Classe `Titolo` con sigla, numero di azioni e lista dei prezzi di chiusura. Se le azioni non sono positive o un prezzo non è positivo (o ci sono meno di due prezzi), `ValueError("MIB: azioni o prezzi non validi")`.
2. Metodi `rendimento()`, dal primo all'ultimo prezzo, e `valore()`, azioni per ultimo prezzo. La funzione `per_rendimento(titolo)` restituisce il rendimento.
3. Classe `Portafoglio` con il titolare e una lista di titoli; metodi `aggiungi`, `cerca(sigla)` e `valore_totale()`.
4. Create il portafoglio di Giulia con i titoli della tabella e stampate i titoli dal rendimento più alto (`sorted` con `key` e `reverse=True`), le ricerche di `BANK` e `MIB` e il valore totale.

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

- MIB con 5 azioni → `MIB: valore 170.50, rendimento 1.8%` in fondo, `Valore totale: 1829.50`
- ENRG con 40 azioni → `ENRG: valore 1004.00, rendimento 4.1%`, `Valore totale: 2161.00`
- `print(port.cerca("ENRG").rendimento() < port.cerca("TECH").rendimento())` → `True`

---

### Challenge · Sport — Il campionato a oggetti (`ch_sport.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_sport)
**Consegna**

1. Classe `Pilota` con nome, scuderia e lista dei tempi sul giro. Se la lista è vuota o un tempo non è positivo, `ValueError("Neri: tempi non validi")`.
2. Metodi `media()` e `migliore()` (il tempo minimo). La funzione `per_media(pilota)` restituisce la media: viene prima il pilota più veloce.
3. Classe `Gara` con il circuito e una lista di piloti; metodi `aggiungi`, `cerca(nome)` e `giro_veloce()`, il miglior tempo tra tutti i piloti.
4. Create la gara di Monza con i piloti della tabella e stampate i piloti in ordine, le ricerche di `Lanza` e `Neri` e il giro più veloce.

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

- terzo giro di Neri `93.4` → `Neri: media 93.33, migliore 93.00` in fondo
- terzo giro di Moro `91.9` → `Giro più veloce: 91.90` e Moro passa davanti a Lanza
- `print(gara.cerca("Ferri").media() < gara.cerca("Moro").media())` → `True`

---

### Challenge · Imprese e marketing — Il negozio online a oggetti (`ch_negozio.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_negozio)
**Consegna**

1. Classe `Prodotto` con nome, prezzo e lista dei pezzi venduti ogni settimana. Se il prezzo non è positivo o una vendita è negativa (o la lista è vuota), `ValueError("lampada: prezzo o vendite non validi")`.
2. Metodi `pezzi()`, il totale venduto, e `fatturato()`, prezzo per pezzi. La funzione `per_fatturato(prodotto)` restituisce il fatturato.
3. Classe `Negozio` con il nome e una lista di prodotti; metodi `aggiungi`, `cerca(nome)` e `fatturato_totale()`.
4. Create il negozio con i prodotti della tabella e stampate i prodotti dal fatturato più alto (`sorted` con `key` e `reverse=True`), le ricerche di `cuffie` e `lampada` e il fatturato totale.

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

- vendite della lampada `[2, 1, 3]` → `lampada: 6 pezzi, fatturato 149.40` in fondo, `Fatturato totale: 1807.20`
- cuffie a `49.00` → `cuffie: 8 pezzi, fatturato 392.00`, dopo la borraccia
- `print(negozio.cerca("quaderno").fatturato() < negozio.cerca("zaino").fatturato())` → `True`

---

### Challenge · Salute e scienza — Lo studio clinico a oggetti (`ch_salute.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_salute)
**Consegna**

1. Classe `Paziente` con codice, gruppo e lista delle pressioni sistoliche misurate a ogni visita. Se ci sono meno di due misure o una misura è fuori da 60–250 mmHg, `ValueError("P05: misure non valide")`.
2. Metodi `variazione()`, ultima misura meno prima, e `migliorato()`, vero se la pressione è scesa di almeno 10 mmHg. La funzione `per_variazione(paziente)` restituisce la variazione: viene prima chi è sceso di più.
3. Classe `Studio` con il nome e una lista di pazienti; metodi `aggiungi`, `cerca(codice)` e `quota_migliorati()`.
4. Create lo studio con i pazienti della tabella e stampate i pazienti in ordine, le ricerche di `P02` e `P05` e la quota di migliorati.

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

- seconda misura di P05 `141` → `P05 (trattamento): variazione -6.0 mmHg` prima di P02, `Migliorati: 60.0%`
- `print(studio.cerca("P03").migliorato())` → `True`
- `print(studio.cerca("P01").variazione() < studio.cerca("P02").variazione())` → `True`

---

### Challenge · Caso e probabilità — Il tavolo da gioco a oggetti (`ch_probabilita.py`)

[Soluzione →](../../codice/L05_classi_oggetti/esercizi.html#sol-ch_probabilita)
**Consegna**

1. Classe `Dado` con il colore e la lista dei risultati dei lanci, registrati a mano. Se la lista è vuota o un risultato è fuori da 1–6, `ValueError("bianco: lanci non validi")`.
2. Metodi `media()` e `quota(faccia)`, la frequenza relativa di una faccia. La funzione `per_media_dado(dado)` restituisce la media.
3. Classe `Tavolo` con il nome e una lista di dadi; metodi `aggiungi`, `cerca(colore)` e `media_generale()`, la media di tutti i lanci di tutti i dadi.
4. Create il tavolo con i dadi della tabella e stampate i dadi dalla media più alta (`reverse=True`), con la quota di 6, le ricerche di `blu` e `bianco` e la media generale.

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

- terzo lancio del bianco `6` → `bianco: media 3.50, quota di 6: 16.7%` dopo il blu, `Media di tutti i lanci: 3.67`
- `print(tavolo.cerca("verde").quota(3))` → `0.3333333333333333`
- `print(tavolo.cerca("verde").media() < tavolo.cerca("rosso").media())` → `True`

---

---

## Domande di verifica

1. Che differenza c'è tra la classe `Esame` e l'oggetto `Esame("Analisi 1", 12, 26)`? Quanti oggetti crea `esame.py`?
2. Ogni metodo ha `self` come primo parametro, ma in `e.punti()` non lo scrivete. Chi lo passa?
3. Perché `print(esami[0])` stampa `<__main__.Esame object at 0x...>` finché non definite `__repr__`?
4. Nelle challenge, che cosa restituisce la funzione passata a `key=` e a cosa serve a `sorted`?
5. Il libretto contiene esami (composizione): fate un altro esempio di oggetto che contiene altri oggetti.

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
