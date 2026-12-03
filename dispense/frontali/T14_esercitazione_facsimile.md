# Lezione 14 — Esercitazione: facsimile d'esame

## Introduzione

Oggi non c'è teoria nuova. Svolgiamo insieme un facsimile d'esame: stessa struttura, stessi punteggi, stessi vincoli di una prova vera. Prima si legge la traccia, poi si prova a fare ogni punto da soli per qualche minuto, poi si guarda la soluzione e si discute. Il tema è una palestra universitaria.

Il codice è in `codice/T14_esercitazione_facsimile/`: `esercizio1.py`, `esercizio2.py`, `esercizio3.py` sono le tracce da completare, `soluzione1.py`, `soluzione2.py`, `soluzione3.py` hanno le soluzioni. Ogni file ha in fondo il suo collaudo: una funzione `collaudo()` con le chiamate degli esempi dentro `print(...)`, e accanto l'output atteso. Si lancia il file e si confronta quello che esce con quello che è scritto.

---

## 1. Come è fatto l'esame

L'esame di programmazione dura un'ora e mezza e ha tre esercizi da 10 punti ciascuno, 30 in totale.

| Esercizio | Argomento | Punti |
|---|---|---|
| 1 | Una classe e funzioni su una lista di oggetti | 10 |
| 2 | Liste e stringhe | 10 |
| 3 | Un algoritmo (cicli, scansioni, cicli annidati) | 10 |

Ogni esercizio è diviso in punti numerati (1.1, 1.2, ...) con il punteggio tra parentesi quadre, per esempio `[2 punti]`. I punti di solito crescono di difficoltà, ma non sono obbligati: si può saltare un punto e farne uno successivo. Spesso un punto usa quelli precedenti (la consegna lo dice), ma se il precedente non funziona si può comunque usarlo come se funzionasse.

### Come si prova il codice

Si consegnano tre file, uno per esercizio. Il codice non si prova riga per riga nell'interprete: si scrive dentro il file. In fondo a ogni file si aggiunge un **collaudo**: una funzione `def collaudo() -> None:` con le chiamate alle funzioni dentro `print(...)`, seguita dalla riga `collaudo()` all'ultima riga del file. Si lancia il file con `python3 esercizio1.py` (oppure con il pulsante Run dell'editor) e si guarda cosa stampa. Il collaudo non dà punti: serve a provare il proprio lavoro. Gli esempi della traccia sono scritti proprio così: un blocco di codice e, sotto, l'output che il programma stampa. Il collaudo può restare nel file consegnato, basta che il file giri senza errori.

Attenzione: `print` di una stringa non mostra gli apici, `print` di una lista sì.

### Le regole

- **Type hints** su tutte le funzioni e su tutti i metodi (parametri e valore di ritorno). Per le variabili sono consigliati.
- **File da consegnare:** `esercizio1.py`, `esercizio2.py`, `esercizio3.py`, uno per esercizio.
- **Nomi e firme:** devono essere esattamente quelli della consegna. La correzione chiama le funzioni per nome.
- **«Non usare ...»:** se la consegna vieta una funzione (`max`, `sum`, `sort`...), il ciclo va scritto a mano. Usarla vuol dire perdere il punto.
- **Niente `import`, dizionari, set, lambda, file, eccezioni.**
- **`return` o `print`:** le funzioni restituiscono, non stampano.

### Cosa si valuta

| Cosa | In pratica |
|---|---|
| Correttezza | Il codice produce i risultati degli esempi e funziona anche nei casi limite (lista vuota, un solo elemento) |
| Rispetto della consegna | Nomi, firme, tipo di ritorno, divieti |
| Chiarezza | Nomi di variabili leggibili, codice ordinato, type hints |
| Idea | Un punto con l'idea giusta e un piccolo errore vale più di un punto vuoto |

---

## 2. La traccia

Tempo: un'ora e mezza. Tutte le funzioni e i metodi devono avere i type hints. File da consegnare: `esercizio1.py`, `esercizio2.py`, `esercizio3.py`. Non si usano dizionari, set, lambda, import, file, try/raise. Dove è scritto «non usare» una funzione, il divieto vale.

### Esercizio 1 — Corsi della palestra [10 punti]

Una palestra universitaria organizza dei corsi (yoga, nuoto, spinning...). Ogni corso ha un nome, un numero di posti e un numero di iscritti. Nel file `esercizio1.py` scrivere la classe `Corso` e due funzioni che lavorano su una lista di corsi.

Nel collaudo, in fondo al file, si usano questi dati:

```python
corsi = [
    Corso("Yoga", 20, 18),
    Corso("Pilates", 15, 15),
    Corso("Spinning", 25, 10),
    Corso("Crossfit", 12, 2),
    Corso("Nuoto", 30, 22),
]
```

**1.1** [2 punti] Scrivere la classe `Corso`. Il costruttore riceve `nome` (str), `posti` (int) e `iscritti` (int, con valore di default 0) e li salva negli attributi con lo stesso nome. Il valore di `posti` è sempre maggiore di 0.

```python
print(Corso("Yoga", 20, 18).posti)
print(Corso("Nuoto", 30).iscritti)
```

Output:

```text
20
0
```

**1.2** [1 punto] Aggiungere il metodo `__repr__` che restituisce una stringa nel formato `Yoga: 18/20 iscritti (90.0%)`. La percentuale è iscritti diviso posti, con una cifra decimale.

```python
print(Corso("Yoga", 20, 18))
```

Output:

```text
Yoga: 18/20 iscritti (90.0%)
```

**1.3** [1 punto] Aggiungere il metodo `occupazione()` che restituisce la frazione di posti occupati (iscritti diviso posti), come `float`.

```python
print(corsi[0].occupazione())
print(corsi[2].occupazione())
```

Output:

```text
0.9
0.4
```

**1.4** [2 punti] Aggiungere il metodo `stato()` che restituisce una stringa in base all'occupazione: `"completo"` se è almeno 1 (tutti i posti presi), `"quasi pieno"` se è almeno 0.7, `"attivo"` se è almeno 0.3, `"a rischio"` altrimenti.

```python
print([c.stato() for c in corsi])
```

Output:

```text
['quasi pieno', 'completo', 'attivo', 'a rischio', 'quasi pieno']
```

**1.5** [2 punti] Scrivere la funzione `corsi_con_stato(corsi, stato)` che riceve una lista di `Corso` e una stringa, e restituisce la lista dei corsi con quello stato, nello stesso ordine della lista iniziale.

```python
print(corsi_con_stato(corsi, "quasi pieno"))
print(corsi_con_stato(corsi, "chiuso"))
```

Output:

```text
[Yoga: 18/20 iscritti (90.0%), Nuoto: 22/30 iscritti (73.3%)]
[]
```

**1.6** [2 punti] Scrivere la funzione `corso_piu_pieno(corsi)` che restituisce il corso con l'occupazione più alta. La lista contiene almeno un corso. A parità vale il primo. Non usare `max()`.

```python
print(corso_piu_pieno(corsi))
```

Output:

```text
Pilates: 15/15 iscritti (100.0%)
```

### Esercizio 2 — Iscrizioni in formato testo [10 punti]

Le iscrizioni arrivano come righe di testo con tre campi separati da `;`: nome e cognome, codice tessera, corso. Esempio: `"  mario ROSSI ;PAL-2026-0042;yoga"`. I nomi sono scritti in modo disordinato. Nel file `esercizio2.py` scrivere le funzioni seguenti.

Nel collaudo, in fondo al file, si usano questi dati:

```python
righe = [
    "  mario ROSSI ;PAL-2026-0042;yoga",
    "giulia bianchi;PAL-2025-0107; NUOTO ",
    "luca verdi;PAL-2026-12;spinning",
    "anna maria de luca;PAL-2024-0003;Pilates",
    "paolo neri;PAL-2026-0150",
]
```

**2.1** [2 punti] Scrivere la funzione `normalizza_nome(nome)` che toglie gli spazi inutili (anche quelli doppi tra le parole) e scrive ogni parola con l'iniziale maiuscola e il resto minuscolo.

```python
print(normalizza_nome("  mario ROSSI "))
print(normalizza_nome("anna   maria  de LUCA"))
```

Output:

```text
Mario Rossi
Anna Maria De Luca
```

**2.2** [2 punti] Scrivere la funzione `sigla(nome)` che riceve un nome già normalizzato e restituisce le iniziali di tutte le parole, in maiuscolo, come stringa.

```python
print(sigla("Mario Rossi"))
print(sigla("Anna Maria De Luca"))
```

Output:

```text
MR
AMDL
```

**2.3** [3 punti] Un codice tessera è valido se ha la forma `PAL-AAAA-NNNN`: le lettere `PAL` maiuscole, un trattino, quattro cifre, un trattino, quattro cifre (13 caratteri in tutto). Scrivere la funzione `codice_valido(codice)` che restituisce `True` o `False`.

```python
print(codice_valido("PAL-2026-0042"))
print(codice_valido("PAL-26-0042"))
print(codice_valido("pal-2026-0042"))
print(codice_valido("PAL-2026-00A2"))
print(codice_valido("PAL-2026-042"))
```

Output:

```text
True
False
False
False
False
```

**2.4** [3 punti] Scrivere la funzione `elabora_iscrizioni(righe)` che riceve una lista di righe `"nome;codice;corso"`. Una riga è scartata se non ha esattamente 3 campi o se il codice non è valido. Per le altre si costruisce la stringa `"SIGLA: Nome Normalizzato (corso)"`, con il corso in minuscolo e senza spazi intorno. Restituire una tupla: la lista delle stringhe costruite e il numero di righe scartate. Si possono usare le funzioni dei punti precedenti.

```python
print(elabora_iscrizioni(righe))
print(elabora_iscrizioni([]))
```

Output:

```text
(['MR: Mario Rossi (yoga)', 'GB: Giulia Bianchi (nuoto)', 'AMDL: Anna Maria De Luca (pilates)'], 2)
([], 0)
```

### Esercizio 3 — Ingressi giornalieri [10 punti]

La palestra registra ogni giorno quante persone sono entrate. I dati sono una lista di interi: `ingressi[0]` è il primo giorno, `ingressi[1]` il secondo, e così via. Nel file `esercizio3.py` scrivere le funzioni seguenti.

Nel collaudo, in fondo al file, si usano questi dati:

```python
ingressi = [12, 30, 25, 8, 40, 41, 35, 38, 5, 22]
```

**3.1** [3 punti] Scrivere la funzione `serie_piu_lunga(ingressi, soglia)` che restituisce la lunghezza della serie più lunga di giorni consecutivi con almeno `soglia` ingressi. Se nessun giorno raggiunge la soglia, restituire 0. Non usare `max()`.

```python
print(serie_piu_lunga(ingressi, 20))
print(serie_piu_lunga(ingressi, 38))
print(serie_piu_lunga(ingressi, 100))
print(serie_piu_lunga([1, 9, 9, 9], 5))
```

Output:

```text
4
2
0
3
```

**3.2** [3 punti] Scrivere la funzione `coppie_giorni(ingressi, totale)` che restituisce la lista delle coppie di giorni `(i, j)`, con `i < j`, in cui la somma degli ingressi è uguale a `totale`. Le coppie sono in ordine di `i` e poi di `j`. Ogni coppia compare una volta sola. Non usare `sum()`.

```python
print(coppie_giorni([10, 25, 15, 30, 5], 40))
print(coppie_giorni([20, 20, 20], 40))
print(coppie_giorni([1, 2, 3], 100))
```

Output:

```text
[(0, 3), (1, 2)]
[(0, 1), (0, 2), (1, 2)]
[]
```

**3.3** [4 punti] Le due sedi della palestra registrano gli ingressi giornalieri e li tengono già in ordine crescente. Scrivere la funzione `fondi(a, b)` che riceve due liste ordinate e restituisce una nuova lista ordinata con tutti gli elementi di entrambe. Non usare `sort()` né `sorted()`: si sfrutta il fatto che le liste sono già ordinate.

```python
print(fondi([2, 5, 9], [1, 5, 7, 12]))
print(fondi([], [3, 4]))
print(fondi([3, 4], []))
```

Output:

```text
[1, 2, 5, 5, 7, 9, 12]
[3, 4]
[3, 4]
```

---

## 3. Soluzioni commentate

Per ogni punto: come leggere la consegna, il ragionamento, il codice, gli errori tipici. Il codice completo è nei file `soluzione1.py`, `soluzione2.py`, `soluzione3.py` in `codice/T14_esercitazione_facsimile/`.

### Esercizio 1 — Corsi della palestra

#### 1.1 — Costruttore [2 punti]

**Come leggere la consegna.** La consegna dà i nomi: la classe si chiama `Corso`, gli attributi `nome`, `posti`, `iscritti`. L'ordine dei parametri è quello scritto. «Valore di default 0» vuol dire `iscritti: int = 0` nella firma.

**Ragionamento.**

1. Il costruttore si chiama sempre `__init__` e il primo parametro è `self`.
2. Per ogni parametro serve una riga `self.x: tipo = x`.
3. Il costruttore non ha `return`: il tipo di ritorno è `None`.

**Codice.**

```python
class Corso:
    def __init__(self, nome: str, posti: int, iscritti: int = 0) -> None:
        self.nome: str = nome
        self.posti: int = posti
        self.iscritti: int = iscritti
```

**Errori tipici.**

- Dimenticare `self.` davanti all'attributo: `nome = nome` non salva nulla.
- Scrivere `return` nel costruttore, o dimenticare `self` tra i parametri.
- Mettere il default a `nome` o `posti` invece che a `iscritti`.

#### 1.2 — __repr__ [1 punto]

**Come leggere la consegna.** Il formato è preciso, spazio per spazio: due punti dopo il nome, la barra tra iscritti e posti, la percentuale tra parentesi. Il testo «iscritti» è fisso. Il punto è piccolo: costa poco se si copia il formato con cura.

**Ragionamento.**

1. `__repr__` restituisce una stringa, non la stampa.
2. La percentuale si ottiene con il formato `.1%` della f-string: moltiplica per 100 da solo e aggiunge il simbolo %.
3. Dentro la f-string si può scrivere direttamente `{self.iscritti / self.posti:.1%}`.

**Codice.**

```python
    # dentro la classe Corso
    def __repr__(self) -> str:
        return f"{self.nome}: {self.iscritti}/{self.posti} iscritti ({self.iscritti / self.posti:.1%})"
```

**Errori tipici.**

- Usare `print` al posto di `return`: il metodo restituisce `None`.
- Scrivere `:.1f` con `* 100`, e poi aggiungere `%` a mano: funziona ma si sbaglia facilmente.
- Dimenticare uno spazio o i due punti: il formato non coincide e il punto è perso.

#### 1.3 — occupazione() [1 punto]

**Come leggere la consegna.** Restituisce un numero (non una stringa, non una percentuale scritta). Non ha parametri oltre a `self`: i dati stanno già nell'oggetto.

**Ragionamento.**

1. Basta una riga: `iscritti / posti`.
2. Si usa `/` (divisione vera), non `//`.

**Codice.**

```python
    # dentro la classe Corso
    def occupazione(self) -> float:
        return self.iscritti / self.posti
```

**Errori tipici.**

- Usare `//`: il risultato diventa 0 per ogni corso non completo.
- Scrivere `iscritti / posti` senza `self.`: errore di nome.
- Aggiungere parametri `iscritti` e `posti` che nell'oggetto ci sono già.

#### 1.4 — stato() [2 punti]

**Come leggere la consegna.** Quattro risultati possibili, quattro fasce. «Almeno» vuol dire `>=`: un corso con occupazione 0.7 esatta è «quasi pieno». Le stringhe vanno scritte uguali alla consegna, accenti e spazi compresi.

**Ragionamento.**

1. Si parte dalla fascia più alta e si scende: così ogni `elif` può contare sul fatto che le condizioni sopra sono già false.
2. Se si parte dal basso, `>= 0.3` sarebbe vero anche per un corso completo.
3. Si può riusare `self.occupazione()` invece di rifare la divisione.

**Codice.**

```python
    # dentro la classe Corso
    def stato(self) -> str:
        occ: float = self.occupazione()
        if occ >= 1:
            return "completo"
        elif occ >= 0.7:
            return "quasi pieno"
        elif occ >= 0.3:
            return "attivo"
        else:
            return "a rischio"
```

**Errori tipici.**

- Ordine delle condizioni sbagliato (dal basso verso l'alto): tutti i corsi risultano «attivo».
- Usare `>` al posto di `>=`: il limite esatto finisce nella fascia sbagliata.
- Stampare con `print` invece di `return`, o scrivere stringhe leggermente diverse.

#### 1.5 — corsi_con_stato [2 punti]

**Come leggere la consegna.** La funzione sta fuori dalla classe (non ha `self`). Restituisce una lista di oggetti `Corso`, non di nomi. Se nessuno ha quello stato la lista è vuota: non serve un caso speciale.

**Ragionamento.**

1. È un filtro: si parte da una lista vuota, si scorre `corsi`, si aggiunge solo chi ha lo stato richiesto.
2. Lo stato di un corso si chiede con `corso.stato()`.
3. Si restituisce la lista alla fine, fuori dal ciclo.

**Codice.**

```python
def corsi_con_stato(corsi: list[Corso], stato: str) -> list[Corso]:
    risultato: list[Corso] = []
    for corso in corsi:
        if corso.stato() == stato:
            risultato.append(corso)
    return risultato
```

**Errori tipici.**

- `return` dentro il ciclo: la funzione si ferma al primo corso.
- Scrivere `corso.stato` senza parentesi: si confronta il metodo, non il risultato.
- Aggiungere `corso.nome` invece di `corso`: la lista contiene stringhe e non oggetti.

#### 1.6 — corso_piu_pieno [2 punti]

**Come leggere la consegna.** La lista ha almeno un corso: non serve gestire il caso vuoto. Il ritorno è un oggetto `Corso`, non un numero. A parità vince il primo: quindi si sostituisce il migliore solo se un corso è strettamente più grande (`>`, non `>=`). `max()` è vietato: serve il ciclo.

**Ragionamento.**

1. Lo schema del massimo: si parte dal primo elemento come «migliore finora».
2. Per ogni corso: se ha occupazione maggiore del migliore, diventa il nuovo migliore.
3. Si restituisce l'oggetto `Corso`, non la sua occupazione.

**Codice.**

```python
def corso_piu_pieno(corsi: list[Corso]) -> Corso:
    migliore: Corso = corsi[0]
    for corso in corsi:
        if corso.occupazione() > migliore.occupazione():
            migliore = corso
    return migliore
```

**Errori tipici.**

- Partire da `migliore = 0` e confrontare l'occupazione con un oggetto, o restituire l'occupazione invece del corso.
- Usare `>=`: a parità si restituisce l'ultimo e non il primo.
- Usare `max()`: è vietato dalla consegna.

### Esercizio 2 — Iscrizioni in formato testo

#### 2.1 — normalizza_nome [2 punti]

**Come leggere la consegna.** Il nome può avere due, tre o quattro parole: la funzione non deve dipendere dal numero. Gli spazi in più sono all'inizio, alla fine e in mezzo.

**Ragionamento.**

1. `split()` senza argomenti spezza sugli spazi e ignora quelli ripetuti: risolve già tutto il problema degli spazi.
2. Ogni parola passa da `capitalize()`: prima lettera maiuscola, resto minuscolo.
3. `" ".join(lista)` rimette insieme con uno spazio solo.

**Codice.**

```python
def normalizza_nome(nome: str) -> str:
    parole: list[str] = nome.split()
    risultato: list[str] = []
    for parola in parole:
        risultato.append(parola.capitalize())
    return " ".join(risultato)
```

**Errori tipici.**

- `nome.split(" ")` con un argomento: gli spazi doppi producono parole vuote.
- Usare `title()` o `capitalize()` sull'intera stringa: solo la prima parola ha la maiuscola.
- Dimenticare di restituire una stringa: si restituisce la lista.

#### 2.2 — sigla [2 punti]

**Come leggere la consegna.** Una lettera per ogni parola, in qualsiasi numero di parole. Il risultato è una stringa (`"MR"`), non una lista di lettere.

**Ragionamento.**

1. Si spezza il nome con `split()`.
2. Si parte da una stringa vuota e si aggiunge la prima lettera (`parola[0]`) di ogni parola.
3. `upper()` rende maiuscola l'iniziale.

**Codice.**

```python
def sigla(nome: str) -> str:
    iniziali: str = ""
    for parola in nome.split():
        iniziali += parola[0].upper()
    return iniziali
```

**Errori tipici.**

- Restituire la lista delle iniziali invece della stringa.
- Usare `parola[1]` (partire da 1 invece che da 0).
- Il `return` dentro il ciclo: si restituisce solo la prima iniziale.

#### 2.3 — codice_valido [3 punti]

**Come leggere la consegna.** Il formato ha una lunghezza fissa e posizioni fisse. «Quattro cifre» vuol dire che tutti e quattro i caratteri devono essere cifre. Maiuscole e minuscole contano.

**Ragionamento.**

1. Prima la lunghezza: se non è 13, il codice è sbagliato e non serve altro (e si evitano indici fuori dai limiti).
2. Poi si controllano i pezzi con lo slicing: `codice[:4]` deve essere `"PAL-"`, `codice[4:8]` quattro cifre, `codice[8]` il trattino, `codice[9:]` quattro cifre.
3. `isdigit()` dice se una stringa contiene solo cifre.
4. Ogni controllo che fallisce fa restituire `False`; l'ultimo controllo si restituisce direttamente.

**Codice.**

```python
def codice_valido(codice: str) -> bool:
    if len(codice) != 13:
        return False
    if codice[:4] != "PAL-":
        return False
    if not codice[4:8].isdigit():
        return False
    if codice[8] != "-":
        return False
    return codice[9:].isdigit()
```

**Errori tipici.**

- Sbagliare gli indici dello slicing (per esempio `codice[4:7]` al posto di `codice[4:8]`): lo slicing esclude l'ultimo indice.
- Dimenticare la lunghezza: «PAL-2026-042» passa o va in errore.
- Scrivere `if ...: return True else: return False` per ogni pezzo: il primo True chiude la funzione senza controllare il resto.

#### 2.4 — elabora_iscrizioni [3 punti]

**Come leggere la consegna.** La consegna dice «si possono usare i punti precedenti»: è un invito. Le righe scartate sono due tipi: pochi campi, oppure codice non valido. Il risultato sono due cose insieme: una tupla `(lista, numero)`. Ogni campo va pulito con `strip()` prima di usarlo.

**Ragionamento.**

1. Due variabili di partenza: la lista `valide` e il contatore `scartate`.
2. Per ogni riga: `split(";")` dà i campi. Si controlla prima `len(campi) == 3`: se i campi sono meno, `campi[1]` darebbe errore.
3. Con `and` il secondo controllo parte solo se il primo è vero.
4. Se è tutto a posto: nome normalizzato, corso pulito e in minuscolo, stringa con f-string. Altrimenti `scartate += 1`.
5. `return valide, scartate` restituisce la tupla.

**Codice.**

```python
def elabora_iscrizioni(righe: list[str]) -> tuple[list[str], int]:
    valide: list[str] = []
    scartate: int = 0
    for riga in righe:
        campi: list[str] = riga.split(";")
        if len(campi) == 3 and codice_valido(campi[1].strip()):
            nome: str = normalizza_nome(campi[0])
            corso: str = campi[2].strip().lower()
            valide.append(f"{sigla(nome)}: {nome} ({corso})")
        else:
            scartate += 1
    return valide, scartate
```

**Errori tipici.**

- Controllare `campi[1]` prima della lunghezza: con una riga corta il programma si ferma con IndexError.
- Dimenticare `strip()` sul codice o sul corso: «NUOTO » e « PAL-...» non si riconoscono.
- Restituire solo la lista, o stampare il numero di scartate invece di restituirlo.

### Esercizio 3 — Ingressi giornalieri

#### 3.1 — serie_piu_lunga [3 punti]

**Come leggere la consegna.** «Consecutivi» vuol dire un giorno dopo l'altro, senza interruzioni. Con soglia 20, nella lista di esempio i giorni 30, 25 formano una serie di 2 e i giorni 40, 41, 35, 38 una serie di 4: vince la seconda. «Almeno» è `>=`.

**Ragionamento.**

1. Basta una scansione della lista con due numeri di «stato»: la lunghezza della serie in corso e la migliore trovata finora.
2. Se il giorno raggiunge la soglia, la serie in corso cresce di 1 e si controlla se è la migliore.
3. Se non la raggiunge, la serie si interrompe: la serie in corso torna a 0.
4. Aggiornare la migliore subito, dentro il ramo vero, copre anche la serie che arriva fino all'ultimo giorno.

**Codice.**

```python
def serie_piu_lunga(ingressi: list[int], soglia: int) -> int:
    migliore: int = 0
    corrente: int = 0
    for valore in ingressi:
        if valore >= soglia:
            corrente += 1
            if corrente > migliore:
                migliore = corrente
        else:
            corrente = 0
    return migliore
```

**Errori tipici.**

- Non azzerare `corrente` quando il giorno è sotto soglia: si contano tutti i giorni buoni, anche non consecutivi.
- Controllare la migliore solo dentro l'`else`: la serie che finisce con l'ultimo giorno non viene contata.
- Usare `>` invece di `>=` con la soglia.

#### 3.2 — coppie_giorni [3 punti]

**Come leggere la consegna.** Si restituiscono gli indici dei giorni, non i valori. «Una volta sola» e `i < j` dicono che (0, 3) e (3, 0) sono la stessa coppia e va tenuta una sola volta; un giorno non si accoppia con sé stesso.

**Ragionamento.**

1. Servono due cicli annidati: il primo sceglie `i`, il secondo sceglie `j`.
2. Perché ogni coppia compaia una volta, `j` parte da `i + 1`.
3. Per ogni coppia si controlla la somma; se è uguale a `totale` si aggiunge la tupla `(i, j)`.
4. Con `range` si usano gli indici perché la consegna li chiede.

**Codice.**

```python
def coppie_giorni(ingressi: list[int], totale: int) -> list[tuple[int, int]]:
    coppie: list[tuple[int, int]] = []
    for i in range(len(ingressi)):
        for j in range(i + 1, len(ingressi)):
            if ingressi[i] + ingressi[j] == totale:
                coppie.append((i, j))
    return coppie
```

**Errori tipici.**

- Far partire `j` da 0: ogni coppia compare due volte, e il giorno con sé stesso.
- Scrivere `coppie.append(i, j)`: append accetta un solo argomento, serve `(i, j)`.
- Restituire i valori (le somme) al posto degli indici.

#### 3.3 — fondi [4 punti]

**Come leggere la consegna.** Le liste sono già ordinate: è l'indizio per l'algoritmo. I valori uguali (il 5 nell'esempio) compaiono entrambi.

**Ragionamento.**

1. Il più piccolo di tutti è il primo di `a` oppure il primo di `b`. Basta confrontare i due.
2. Si tengono due indici: `i` per `a` e `j` per `b`, entrambi da 0.
3. Finché ci sono elementi in tutte e due le liste: si prende il più piccolo, si aggiunge al risultato e si avanza solo nella lista da cui è stato preso.
4. Quando una lista finisce, nell'altra restano elementi già ordinati e più grandi di tutto quello che è nel risultato: si copiano in fondo.
5. Due cicli `while` finali: uno per `a`, uno per `b`; uno solo dei due farà qualcosa.

**Codice.**

```python
def fondi(a: list[int], b: list[int]) -> list[int]:
    risultato: list[int] = []
    i: int = 0
    j: int = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            risultato.append(a[i])
            i += 1
        else:
            risultato.append(b[j])
            j += 1
    while i < len(a):
        risultato.append(a[i])
        i += 1
    while j < len(b):
        risultato.append(b[j])
        j += 1
    return risultato
```

**Errori tipici.**

- Dimenticare di copiare gli elementi rimasti: gli ultimi valori spariscono.
- Dimenticare `i += 1` o `j += 1`: il ciclo non finisce.
- Usare `+` e `sorted()`: è proprio quello che la consegna vieta.
- Avanzare in tutte e due le liste a ogni passo.

---

## 4. Consigli per l'esame

1. Leggi tutta la traccia prima di scrivere: 5 minuti per decidere da dove partire.
2. Parti da ciò che sai fare meglio: i punti sono indipendenti. Un punto lasciato in bianco costa più di un punto sbagliato.
3. Copia la firma dalla consegna: nome, parametri e ordine devono essere identici.
4. Prima di scrivere il codice, prova gli esempi della consegna a mano.
5. Distingui `return` e `print`: la funzione restituisce, non stampa.
6. Se la consegna dice «non usare» qualcosa, scrivi il ciclo a mano.
7. Pensa ai casi limite: lista vuota, un solo elemento, nessuno che soddisfa la condizione.
8. Se non riesci a finire un punto, scrivi la firma e un commento con l'idea: può valere punti.
9. Negli ultimi 15 minuti rileggi: type hints, return, nomi di funzioni, file giusto per ogni esercizio.
10. Esegui il codice con gli esempi della traccia prima di consegnare: un errore di sintassi vale zero su tutto il file.

### Come usare questo facsimile per prepararsi

1. Apri `esercizio1.py`, `esercizio2.py`, `esercizio3.py` e prova a risolvere tutto da solo, con un'ora e mezza di tempo.
2. Lancia `python3 esercizio1.py` (e gli altri): il collaudo in fondo stampa i risultati: confrontali con quelli scritti nei commenti.
3. Solo alla fine confronta con `soluzione1.py`, `soluzione2.py`, `soluzione3.py`.
4. Per i punti che non sono venuti, rileggi la soluzione commentata e riscrivila senza guardare.

---

## Osservazioni finali

Un esame di programmazione si prepara scrivendo codice, non leggendolo. Il facsimile è fatto per questo: i punti sono piccoli, indipendenti e si possono provare uno alla volta.
