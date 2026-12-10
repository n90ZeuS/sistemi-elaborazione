# Sistemi di Elaborazione — Calendario delle lezioni

**Lezioni frontali:** 17 | **Laboratori:** 8 | **Totale:** 25 incontri

---

## Blocco tematico — Fondamenti: la macchina e l'informazione

*Le sezioni qui sotto sono raggruppate per tema, non in ordine cronologico. L'ordine reale di svolgimento è nello schema in fondo alla pagina.*

---

### T01 — Informazione, bit e sistemi di numerazione

**Quando:** mercoledì 30 settembre 2026, 10:30-12:30 — P1 - Ricci Curbastro — nello stesso incontro anche T00, apertura del corso

**Argomenti dal programma:** §1.1.1, §1.1.2

| Tema | Contenuto |
|------|-----------|
| Apertura del corso | Cos'è questo corso, perché un futuro statistico deve capire le macchine e saper programmare |
| Che cos'è l'informazione | Il bit come unità elementare, riduzione dell'incertezza, Claude Shannon e la teoria dell'informazione (1948) |
| Unità di misura | Dal bit al byte, KB/MB/GB/TB, la distinzione SI vs IEC (perché il disco da 1 TB mostra 931 GB) |
| Sistemi di numerazione | Posizionale, base 10 (dieci dita), base 2 (due stati elettrici) — conversioni, aritmetica binaria |
| Esadecimale e ottale | Perché esistono, dove si incontrano (colori HTML, indirizzi di memoria) |

**Esercizi in aula:** conversioni tra basi, somme in binario.

**Filo conduttore:** *Tutto ciò che un computer fa è manipolare bit — ma noi possiamo pensare a livelli più alti.*

---

### T02 — Logica booleana e storia del calcolo

**Quando:** venerdì 2 ottobre 2026, 12:30-14:30 — B - Complesso Piovego

**Argomenti dal programma:** §1.1.3, §1.1.4

| Tema | Contenuto |
|------|-----------|
| Algebra di Boole | George Boole (1854): la logica come algebra. AND, OR, NOT — tabelle di verità |
| Porte logiche | NAND come porta universale. Shannon (1937): la tesi che collega Boole ai circuiti |
| Espressioni booleane | Semplificazione, applicazioni pratiche (ogni `if` è algebra booleana) |
| Storia del calcolo | Abaco → Pascal → Leibniz (binario e I Ching!) → Babbage e Ada Lovelace → Turing e la calcolabilità → Enigma |
| Dall'elettronica al silicio | ENIAC (30 tonnellate) → valvole → transistor (1947) → circuiti integrati (1958) → microprocessori (1971, Intel 4004) → legge di Moore |

**Filo conduttore:** *200 anni di idee per arrivare a un chip grande quanto un'unghia — ogni passo è un'astrazione in più.*

---

### T03 — Architettura degli elaboratori

**Quando:** mercoledì 7 ottobre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §1.2.1, §1.2.2, §1.2.3, §1.2.4

| Tema | Contenuto |
|------|-----------|
| Modello di von Neumann | Il "First Draft" (1945), l'idea del programma memorizzato. CPU (ALU + Unità di controllo + Registri), RAM, I/O, Bus |
| Ciclo fetch-decode-execute | Il cuore della macchina: miliardi di volte al secondo. Clock e GHz. Cenni su pipelining |
| Gerarchia di memoria | La piramide: registri → cache (L1/L2/L3) → RAM → SSD/HDD → cloud. Principio di località (temporale e spaziale) |
| Parallelismo moderno | Fine della corsa ai GHz (~2005). Multi-core, GPU (perché dominano nel ML), cenni su TPU, ARM, Apple Silicon |
| Prospettiva futura | Limiti della miniaturizzazione, quantum computing |

**Dimostrazione live (opzionale):** mostrare il Task Manager / Activity Monitor per vedere CPU, RAM, processi in tempo reale — la teoria prende vita.

**Filo conduttore:** *Il modello di von Neumann ha 80 anni e funziona ancora — ma i suoi limiti guidano l'innovazione.*

---

### T04 — Sistemi operativi e software di sistema

**Quando:** mercoledì 2 dicembre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §1.3

| Tema | Contenuto |
|------|-----------|
| Perché serve un sistema operativo | Il problema: hardware complesso, programmi tanti, risorse limitate — serve un "direttore d'orchestra". Astrazione dell'hardware, gestione risorse, interfaccia utente, sicurezza |
| Storia dei SO | Sistemi batch (anni '50-'60, schede perforate) → time-sharing (anni '60, Multics) → **Unix** (1969, Thompson e Ritchie, Bell Labs: "fare una cosa sola e farla bene") → MS-DOS → Windows → Macintosh → macOS |
| Linux | Linus Torvalds (1991): open-source, 96% dei server mondiali, tutti i supercomputer, Android. Filosofia e impatto |
| Gestione dei processi | Multitasking, scheduling (round-robin, priorità), l'illusione della simultaneità. Cenni su thread e race condition |
| Gestione della memoria | Memoria virtuale: ogni processo crede di avere tutta la memoria. Paginazione, swap. Perché il PC rallenta con troppi programmi |
| File system | Organizzazione logica: file, directory, percorsi assoluti e relativi. Metadati. NTFS, ext4, APFS. Perché la chiavetta USB usa FAT32/exFAT |
| Reti e internet | TCP/IP, HTTP/HTTPS, client-server. Internet vs World Wide Web (Berners-Lee, 1989, CERN). Cloud computing. API: come i programmi parlano tra loro |

**Dimostrazione live (opzionale):** aprire il terminale, mostrare i processi (`ps`, Activity Monitor), navigare il file system, mostrare un percorso assoluto vs relativo.

**Filo conduttore:** *Il sistema operativo è il software più importante che non vedete mai — fa funzionare tutto il resto.*

---

### T05 — Rappresentazione dei dati

**Quando:** mercoledì 16 dicembre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §1.4

| Tema | Contenuto |
|------|-----------|
| Numeri interi | Rappresentazione binaria, complemento a due (la sottrazione diventa addizione). Overflow: il bug dell'anno 2038, l'esplosione dell'Ariane 5 (1996). Interi a 32 vs 64 bit |
| Floating point | **IEEE 754** (1985): segno, esponente, mantissa. Perché `0.1 + 0.2 ≠ 0.3` — non è un bug, è la natura della rappresentazione. Il disastro del Patriot (1991). Valori speciali: ∞, NaN |
| Testo e codifiche | **ASCII** (1963, 128 caratteri, solo inglese) → il caos delle estensioni (ISO 8859, Shift-JIS, mojibake) → **Unicode** e **UTF-8** (Thompson e Pike, 1992, su una tovaglietta di carta). Perché UTF-8 ha vinto (compatibilità ASCII, efficienza, universalità) |
| Immagini, audio, video | Pixel e RGB, risoluzione, profondità di colore. JPEG vs PNG (con perdita vs senza). Campionamento audio (Nyquist-Shannon): perché il CD è 44.100 Hz. Compressione video. **Un'immagine è una matrice di numeri** — collegamento diretto con NumPy |
| Formati di dati strutturati | **CSV**: semplice, universale, problematico (separatori, virgolette). **JSON**: gerarchico, formato delle API. **XML**: verboso, istituzionale. **Excel**: onnipresente, pericoloso (geni rinominati come date!). **Parquet/HDF5**: binari, veloci per grandi dataset |

**Dimostrazione live:** aprire un file CSV con encoding sbagliato (mojibake dal vivo); mostrare `0.1 + 0.2` in un terminale Python; aprire un'immagine come matrice di numeri.

**Filo conduttore:** *I dati sono rappresentazioni imperfette della realtà — capire come sono codificati evita errori gravi.*

---

### T06 — Dal problema al programma

**Quando:** venerdì 9 ottobre 2026, 12:30-14:30 — B - Complesso Piovego

**Argomenti dal programma:** §P.1, §P.2, §P.3, §P.4

| Tema | Contenuto |
|------|-----------|
| Algoritmo | Definizione, proprietà (finitezza, determinismo, generalità). Da al-Khwarizmi alla formalizzazione di Turing |
| Programma e processo | Programma = algoritmo codificato (testo statico). Processo = programma in esecuzione (entità dinamica). Il percorso: problema → algoritmo → programma → processo |
| Pensiero computazionale | Wing (2006): decomposizione, pattern, astrazione, progettazione algoritmica. Problem solving strutturato. Analogia col metodo scientifico |
| Strumenti di progettazione | Pseudocodice, diagrammi di flusso, raffinamenti successivi (Wirth). Top-down vs bottom-up. Debugging come metodo scientifico |
| Linguaggi di programmazione | Codice macchina → Assembly → alto livello. Fortran, COBOL, C, Python. Livelli di astrazione. Paradigmi: imperativo, procedurale, OOP, funzionale |
| Compilazione vs interpretazione | Vantaggi e svantaggi. L'approccio ibrido. Java e il JIT |
| L'interprete Python | CPython: sorgente → bytecode (.pyc) → PVM. REPL, script, Jupyter. Perché Python è "lento" e perché spesso non importa. Cenni: PyPy, Cython. GIL |
| Dove si colloca Python | Guido van Rossum, Natale 1989. Alto livello, multi-paradigma, tipizzato dinamicamente con type hints. Lo Zen of Python |

**Dimostrazione live:** mostrare `import this` (Zen of Python). Risolvere un problema semplice: prima in pseudocodice, poi in Python.

**Filo conduttore:** *Questa lezione è il ponte tra capire la macchina e parlarle. Da qui in poi, programmiamo.*

---

## Blocco tematico — Programmazione in Python

*Le sezioni qui sotto sono raggruppate per tema, non in ordine cronologico. L'ordine reale di svolgimento è nello schema in fondo alla pagina.*

---

### T07 — Primi passi in Python

**Quando:** mercoledì 14 ottobre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §2.1.1, §2.1.2, §2.1.3

| Tema | Contenuto |
|------|-----------|
| Il primo programma | `print("Hello, World!")` — Kernighan (1978). Anatomia di un'istruzione. L'indentazione come sintassi |
| Variabili e assegnamento | Un nome che punta a un oggetto (non una scatola). `=` come etichetta. Assegnamento multiplo e unpacking |
| Naming conventions | PEP 8: `snake_case`, `UPPER_CASE`, nomi significativi. Il nome come documentazione |
| Tipi fondamentali | `int`, `float`, `str`, `bool`, `None`. `type()` e conversioni. Tutto è un oggetto |
| Type hints fin da subito | `eta: int = 25`, `nome: str = "Mario"` — perché li usiamo: chiarezza, rigore, strumenti |

**Live coding:** scrivere piccoli programmi passo per passo, mostrando il REPL e poi un file .py. Mostrare i type hints come pratica naturale.

---

### T08 — Operatori, I/O e strutture condizionali

**Quando:** venerdì 16 ottobre 2026, 12:30-14:30 — B - Complesso Piovego

**Argomenti dal programma:** §2.1.4, §2.1.5, §2.2.1

| Tema | Contenuto |
|------|-----------|
| Operatori | Aritmetici (`/` vs `//`, perché Python 3 ha corretto `/`), confronto (`==` vs `is`), logici (`and`, `or`, `not` — short-circuit), appartenenza (`in`), precedenza |
| Input e output | `print()` con opzioni, f-string (`f"{media:.2f}"`), `input()` restituisce sempre str |
| Condizionali | `if`, `if/else`, `if/elif/else`. Condizioni composte. Operatore ternario |
| Best practice | Early return, evitare nesting, truthy/falsy, non confrontare con `== True` |
| Validazione input | Sempre validare i dati dall'esterno — prima applicazione del pensiero difensivo |

**Live coding:** programma interattivo che chiede un voto e restituisce la valutazione (insufficiente/sufficiente/buono/ottimo), con validazione dell'input.

---

### 🖥️ L01 — Ambiente Python, variabili, tipi e condizionali

**Quando:** giovedì 22 ottobre 2026, 12:30-14:30 e 14:30-16:30 — SC140 (due turni)

**Prerequisiti frontali:** T07, T08

| Attività | Descrizione |
|----------|-------------|
| Preparazione | Verifica di Python, cartella di lavoro in VS Code, primo file `saluto.py` eseguito da terminale |
| Esercizi 1-3 | Operatori aritmetici; conversione Celsius-Fahrenheit con `input()`; prezzo con IVA (formati `.2f` e `.0%`) |
| Esercizi 4-5 | Indice di massa corporea con validazione e classi; bancomat con condizioni annidate |
| Sfida | Data una temperatura in Celsius, convertirla in Fahrenheit e classificarla (gelido/freddo/mite/caldo/torrido) |

**Nota metodologica:** tutti gli esercizi usano type hints. Il linter viene introdotto come strumento di feedback immediato.

---

### T09 — Cicli

**Quando:** mercoledì 21 ottobre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §2.2.2, §2.2.3

| Tema | Contenuto |
|------|-----------|
| Il ciclo `for` | Iterazione su sequenze. `range(start, stop, step)` — perché stop è escluso |
| `enumerate()` e `zip()` | Iterare con indice, iterare in parallelo — pattern idiomatici |
| Il ciclo `while` | Quando non sai quante iterazioni servono. Il pericolo del ciclo infinito |
| Controllo del flusso | `break`, `continue`, `while True + break`. `for` vs `while`: nel 90% dei casi, `for` è la scelta giusta |
| Cicli annidati | Quando servono (matrici, combinazioni) e quando sono un segnale di allarme |
| Pattern comuni | Accumulatore, contatore, ricerca, filtro — riconoscere i pattern ricorrenti |

**Live coding:** calcolo di statistiche descrittive (media, varianza) su una lista di valori usando solo cicli — poi confronto con le funzioni built-in.

---

### T10 — Stringhe

**Quando:** mercoledì 28 ottobre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §2.3.6

| Tema | Contenuto |
|------|-----------|
| Soluzioni del laboratorio 1 | Temperatura, IMC, bancomat, sfida temperatura |
| Stringhe come sequenze | Sequenze immutabili, indici, slicing, ciclo `for` su una stringa |
| Metodi fondamentali | `strip()`, `replace()`, `count()`, `find()`, `index()`, `startswith()`, `endswith()`, `upper()`, `lower()`, `title()`, `isdigit()`, `isalpha()` |
| Formattare i numeri | Formati `.2f` e `.1%` nelle f-string |
| Esercizi in aula | Contare un carattere, separare nome ed estensione di un file, nome e iniziali, controllo di un CAP |

---

### 🖥️ L02 — Cicli e stringhe

**Quando:** giovedì 29 ottobre 2026, 12:30-14:30 e 14:30-16:30 — SC140 (due turni)

**Prerequisiti frontali:** T09, T10

| Attività | Descrizione |
|----------|-------------|
| Tema | Esercizi a tema Halloween, in ordine di difficoltà |
| Esercizi 1-4 | Epidemia zombie (`for`), giorno in cui cade la città (`while`), numeri del venerdì 17, divisori e numeri primi (la cena di Dracula) |
| Esercizi 5-6 | L'epitaffio: costo dell'incisione contando lettere, cifre e simboli; anagrammi confrontando `count()` lettera per lettera |
| Esercizi 7-8 | Bottino della notte: caramelle lette casa per casa finché l'utente scrive «fine» (totale, media, casa più generosa, percentuale di porte chiuse); login di Dracula con controllo dei requisiti |
| Sfida | Simulazione di un'apocalisse zombie con esercito: vittoria, apocalisse o stallo |

---

### T11 — Liste e tuple

**Quando:** mercoledì 4 novembre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §2.3.1, §2.3.2

| Tema | Contenuto |
|------|-----------|
| Liste | Sequenza ordinata e mutabile. Indicizzazione (perché da 0 — Dijkstra), indici negativi, slicing |
| Metodi delle liste | `append()`, `extend()`, `insert()`, `remove()`, `pop()`, `sort()`, `reverse()`, `index()`, `count()` |
| Riferimenti e copie | `b = a` non copia! Alias vs copia shallow vs deep copy — disegnare i diagrammi in memoria |
| Tuple | Sequenza ordinata e immutabile. Perché esistono: garanzia, hashabilità, efficienza |
| Unpacking | `lat, lon = coordinate` — idiomatico con tuple, valori di ritorno multipli |
| Named tuple | Cenni: tuple con campi nominati, un passo verso le classi |
| List comprehension | Sintassi, filtro, quando usare invece un ciclo `for` |
| Stringhe e liste | `split()` e `join()`; pulire una riga di dati con strip + split + comprehension |

**Live coding:** gestione di un elenco di studenti con operazioni CRUD (create, read, update, delete) su lista. Mostrare visivamente il problema alias vs copia.

---

### 🖥️ L03 — Strutture dati

**Quando:** giovedì 12 novembre 2026, 12:30-14:30 e 14:30-16:30 — SC140 (due turni)

**Prerequisiti frontali:** T11

| Attività | Descrizione |
|----------|-------------|
| Riscaldamento | 10 passi brevi su liste, tuple, dizionari e set (`riscaldamento.py`) |
| Esercizi 1-3 | L'appello di Statistica; Come arrivate in aula; La sessione invernale |
| Extra 1-5 (a casa) | La coda in mensa; Chi segue cosa; Il libretto; Scuola di provenienza ed esito; Ore di studio |
| Challenge a scelta | Mercati e finanza: Il portafoglio; Sport: Il campionato; Imprese e marketing: Il negozio online; Salute e scienza: Lo studio clinico; Caso e probabilità: Il tavolo da gioco |
| Soluzioni | All'inizio della lezione T19 |

---

### T12 — Funzioni: fondamenti

**Quando:** mercoledì 11 novembre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §2.4.1, §2.4.2, §2.4.3, §2.4.4

| Tema | Contenuto |
|------|-----------|
| Perché le funzioni | Riuso, astrazione, decomposizione. Storia delle subroutine |
| Definire funzioni | `def`, parametri tipizzati, `-> tipo_ritorno`, docstring, `return`. Return multipli (tuple) |
| Parametri | Posizionali, con default, keyword. `*args` e `**kwargs` (cenni). Il pericolo del default mutabile |
| Scope e namespace | Locale, globale, built-in. Regola LEGB. Perché evitare `global` |
| Docstring | Formato consigliato: descrizione, Args, Returns, Raises. `help()` |
| Best practice | Funzioni brevi e focalizzate. Comunicare via parametri/return, non via globali. Type hints su ogni funzione |

**Live coding:** refactoring — prendere un programma monolitico (calcolo statistiche) e scomporlo in funzioni con type hints e docstring.

---

### 🖥️ L04 — Funzioni e modularità

**Quando:** giovedì 19 novembre 2026, 12:30-14:30 e 14:30-16:30 — SC140 (due turni)

**Prerequisiti frontali:** T12

| Attività | Descrizione |
|----------|-------------|
| Riscaldamento | 16 passi brevi per scrivere e chiamare funzioni, dal saluto a funzioni che ne chiamano altre (`riscaldamento.py`) |
| Esercizi 1-4 | Esito dell'esame; Media ponderata; Media e varianza a mano; Tempi di viaggio |
| Esercizi 5-8 | Quanto manca all'esame; Classifica del corso; Come arrivate in università; Frequentanti e non frequentanti |
| Challenge a scelta | Mercati e finanza: Rischio e rendimento; Sport: Il passo gara; Imprese e marketing: Margini e sconti; Salute e scienza: Le variazioni di pressione; Caso e probabilità: Tanti lanci |
| Soluzioni | All'inizio della lezione T18 |

---

### T13 — Programmazione orientata agli oggetti

**Quando:** mercoledì 25 novembre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §2.6

| Tema | Contenuto |
|------|-----------|
| Perché gli oggetti | Il problema della crescita. Stato + comportamento. "Già usate oggetti: `'ciao'.upper()`" |
| Storia | Simula 67 (Dahl e Nygaard), Smalltalk (Alan Kay). "Il miglior modo di predire il futuro è inventarlo" |
| Classi e istanze | `class`, `__init__`, `self`, attributi, metodi. Type hints negli attributi |
| Esempio completo | La classe `Studente`: attributi tipizzati, metodi con validazione, docstring |
| Metodi speciali | `__str__`, `__repr__`, `__len__`, `__eq__` — le classi si comportano come i tipi built-in |
| Ereditarietà | `super()`, relazione "è un" vs "ha un", preferire la composizione |
| Cenni avanzati | Incapsulamento (convenzione `_`), `@property`. Classi nelle librerie: DataFrame è un oggetto, un modello scikit-learn è un oggetto |

**Live coding:** costruire la classe `Studente` passo per passo, aggiungendo progressivamente attributi, metodi, validazione, `__str__`, e infine `StudenteLavoratore` con ereditarietà.

---

### T14 — Esercitazione: facsimile d'esame

**Quando:** venerdì 4 dicembre 2026, 12:30-14:30 — B - Complesso Piovego

Lezione di soli esercizi: un facsimile d'esame (tre esercizi da 10 punti: una classe, liste e stringhe, un algoritmo) risolto insieme in aula.
---

### 🖥️ L05 — Classi e oggetti

**Quando:** giovedì 10 dicembre 2026, 12:30-14:30 e 14:30-16:30 — SC140 (due turni)

**Prerequisiti frontali:** T13

| Attività | Descrizione |
|----------|-------------|
| Riscaldamento | 12 passi brevi su classi e oggetti, da una classe con due attributi a un oggetto che contiene una lista di oggetti (`riscaldamento.py`) |
| Esercizi 1-3 | Un esame del libretto; La tessera della mensa; Il libretto: un oggetto che contiene oggetti |
| Challenge a scelta | Mercati e finanza: Il portafoglio a oggetti; Sport: Il campionato a oggetti; Imprese e marketing: Il negozio online a oggetti; Salute e scienza: Lo studio clinico a oggetti; Caso e probabilità: Il tavolo da gioco a oggetti |
| Soluzioni | All'inizio del laboratorio L10 |

---

### T15 — Cicli annidati e ordinamento

**Quando:** mercoledì 9 dicembre 2026, 10:30-12:30 — P1 - Ricci Curbastro

**Argomenti dal programma:** §2.2.5

| Tema | Contenuto |
|------|-----------|
| Ciclo dentro ciclo | Quante volte gira il corpo: n·m, n·(n−1)/2 |
| Coppie | Tutte le coppie, coppie senza ripetizioni (`j` da `i + 1`) |
| Tabelle | Liste di liste: righe e colonne, somme per riga e per colonna |
| Selection sort | Cerca il minimo della parte non ordinata e lo mette in testa |
| Bubble sort | Scambi tra elementi vicini, uscita anticipata se non ci sono scambi |
| Insertion sort | Inserisce ogni elemento al suo posto nella parte già ordinata |
| In pratica | Stesso risultato di `sorted()` e `.sort()` |

---

### 🖥️ L06 — Cicli annidati e ordinamento

**Quando:** giovedì 17 dicembre 2026, 12:30-14:30 e 14:30-16:30 — SC140 (due turni)

**Prerequisiti frontali:** T15

Riscaldamento sui cicli annidati, esercizi in aula sugli algoritmi di ordinamento, challenge a scelta tra i 5 temi, extra a casa con soluzione.

---

### 🖥️ L07 — Simulazione d'esame

**Quando:** giovedì 7 gennaio 2027, 12:30-14:30 e 14:30-16:30 — SC140 (due turni)

**Prerequisiti frontali:** T15

Simulazione d'esame in condizioni reali: tre esercizi da 10 punti, un'ora e mezza. *Materiale in preparazione.*

---

### T16 — Correzione della simulazione d'esame

**Quando:** mercoledì 13 gennaio 2027, 10:30-12:30 — P1 - Ricci Curbastro

Ultima lezione: correzione in aula della simulazione del 7 gennaio. *Materiale in preparazione.*

---

### 🖥️ L08 — Ripasso d'esame

**Quando:** giovedì 14 gennaio 2027, 12:30-14:30 e 14:30-16:30 — SC140 (due turni)

**Prerequisiti frontali:** T16

Ripasso mirato dopo la correzione della simulazione: riscaldamento «trova l'errore» sugli errori più frequenti, poi tre blocchi di esercizi in stile esame (classi; liste e stringhe; algoritmi). Ognuno lavora sul blocco dove ha preso meno punti. Soluzioni online. *Materiale in preparazione.*

---

## Materiale extra — fuori programma

*Lezioni e laboratori non presentati in aula e senza data: restano disponibili come materiale aggiuntivo e non fanno parte del programma d'esame.*

---

### T17 — Dizionari, set e mutabilità

**Argomenti dal programma:** §2.3.3, §2.3.4, §2.3.5

| Tema | Contenuto |
|------|-----------|
| Dizionari | Coppie chiave-valore, accesso O(1). Hash table sotto il cofano. Perché le chiavi devono essere immutabili |
| Metodi dei dizionari | `get()` con default, `keys()`, `values()`, `items()`, `update()`, `pop()` |
| `defaultdict` e `Counter` | Dal modulo `collections`: strumenti potentissimi per conteggi e raggruppamenti |
| Set | Insiemi matematici in Python. Operazioni: `\|`, `&`, `-`, `^`. Test di appartenenza O(1) |
| Dict e set comprehension | `{k: v for ...}`, `{x for ...}`; normalizzare categorie, da CSV a dizionari |
| Mutabilità vs immutabilità | Mutabili: list, dict, set. Immutabili: int, float, str, tuple, frozenset. Perché importa: side effect, chiavi dizionario, prevedibilità |
| Scegliere la struttura giusta | Lista vs tupla vs dizionario vs set: regola del "meno potente che risolve il problema" |
| Cenni sulla complessità | Perché `x in set` è O(1) e `x in list` è O(n) — introduzione informale alla notazione Big O. Perché conta quando i dati crescono |

**Live coding:** analisi di frequenza delle parole in un testo usando `Counter`. Operazioni insiemistiche su due gruppi di studenti (iscritti a due corsi diversi: chi segue entrambi? chi solo uno?).

---

### T18 — File, dati e gestione degli errori

**Argomenti dal programma:** §2.5.1, §2.5.2, §2.5.3, §2.5.4

| Tema | Contenuto |
|------|-----------|
| Aprire file | `open()`, modalità (`r`, `w`, `a`), encoding. Il context manager `with` — sempre |
| Leggere e scrivere | `read()`, `readline()`, iterazione riga per riga, `write()` |
| `pathlib` | Percorsi cross-platform moderni: `Path("dati") / "file.csv"` |
| CSV | Modulo `csv`, `DictReader`, separatori europei (`;`). Anticipazione: Pandas semplificherà tutto |
| JSON | `json.load()`, `json.dump()`. Corrispondenza tipi JSON ↔ Python. Uso con API |
| Eccezioni | `try/except`: catturare errori specifici. Gerarchia delle eccezioni |
| Best practice | EAFP vs LBYL. `else` e `finally`. `raise` per validare input. Mai `except Exception:` generico |

**Live coding:** leggere un CSV reale (con problemi: encoding sbagliato, righe mancanti, valori anomali), gestire ogni errore con try/except, produrre un report pulito.

---

### T19 — Funzioni avanzate, moduli e ambienti

**Argomenti dal programma:** §2.4.5, §2.4.6

| Tema | Contenuto |
|------|-----------|
| Funzioni come oggetti | Funzioni di prima classe: assegnare a variabili, passare come argomenti |
| Lambda | Funzioni anonime: `lambda x: x**2`. Quando usarle (argomento di `sorted`, `map`, `filter`) e quando no |
| `sorted()` con `key=` | Pattern potentissimo: ordinare per criterio personalizzato |
| `map()`, `filter()` | Strumenti funzionali, confronto con comprehension (in Python le comprehension sono generalmente preferite) |
| Moduli e `import` | Un file .py è un modulo. `import`, `from ... import`, alias. La libreria standard ("batteries included") |
| Pacchetti esterni e `pip` | PyPI (500.000+ pacchetti). `pip install` |
| Virtual environment | Perché servono, come crearli e usarli. `requirements.txt` per la riproducibilità |

**Live coding:** usare `sorted()` con `key=lambda` per ordinare dati complessi. Creare un modulo con funzioni statistiche e importarlo.

---

### T20 — NumPy, Pandas e visualizzazione

**Argomenti dal programma:** §2.7.1, §2.7.2, §2.7.3, §2.7.4 (cenni), §2.8 (cenni), §2.9 (consolidamento)

*Questa è la lezione più densa: il ritmo è volutamente rapido perché gli studenti hanno ormai le basi per assorbire concetti nuovi velocemente. Il laboratorio 10 e 8 daranno il tempo di praticare.*

| Tema | Contenuto |
|------|-----------|
| **NumPy** | |
| Perché esiste | Liste Python lente per il calcolo numerico. Memoria contigua vs oggetti sparsi. Da Numeric (1995) a NumPy (2005, Travis Oliphant) |
| `ndarray` | Creazione, `shape`, `dtype`, indicizzazione, slicing. Array 1D e 2D |
| Vettorizzazione | Il concetto fondamentale: operazioni sull'intero array senza cicli. Confronto performance vs lista Python |
| Funzioni | `np.mean`, `np.std`, `np.sum`. Broadcasting. `np.random` per generare campioni da distribuzioni |
| **Pandas** | |
| La rivoluzione | Wes McKinney (2008). Series e DataFrame |
| Caricare e esplorare | `read_csv()`, `head()`, `info()`, `describe()`, `value_counts()` |
| Selezionare e filtrare | Selezione colonne, filtro righe, `iloc` e `loc` |
| Pulizia e trasformazioni | `dropna()`, `fillna()`, `groupby()` + aggregazioni, `merge()`, method chaining |
| **Visualizzazione** | |
| Matplotlib | `pyplot`: `hist`, `scatter`, `bar`, `boxplot`. Etichette, titoli, legende, subplots. John Hunter (2003) |
| Seaborn | Grafici statistici: `boxplot`, `heatmap`, `pairplot`. Integrazione con Pandas |
| Grammatica visiva | Edward Tufte e il data-ink ratio: massimizzare l'informazione, minimizzare il superfluo |
| **Orizzonti** | |
| SciPy e scikit-learn | Cenni: `scipy.stats` (test t, distribuzioni), scikit-learn (pattern fit/predict) |
| API e automazione | Cenni: raccogliere dati da API REST (`requests`), basi di dati e SQL (`sqlite3`, `pandas.read_sql`), automazione con script |
| AI e futuro | LLM come strumenti per il programmatore. Il ruolo dello statistico nell'era dell'AI: pensiero critico, interpretazione, bias |
| **Best practice consolidate** | |
| Strumenti professionali | Linter (`ruff`), formatter (`black`), type checker (`mypy`). Testing (`assert`, cenni `pytest`). Debugging sistematico (traceback, print strategico, debugger VS Code). Struttura di un progetto. Riproducibilità (venv, seed, `requirements.txt`). DRY, KISS |

**Live coding:** caricare un dataset CSV in Pandas, esplorarlo, pulirlo, calcolare statistiche per gruppo, visualizzare con Matplotlib/Seaborn — il percorso completo in 15 minuti.

**Messaggio finale:** *La programmazione è un mezzo, non un fine. Ma è il mezzo più potente che avete per trasformare i dati in conoscenza. I fondamenti che avete acquisito vi permetteranno di imparare qualsiasi strumento futuro.*

---

### 🖥️ L09 — File e gestione dati

**Prerequisiti frontali:** T18

| Attività | Descrizione |
|----------|-------------|
| Esercizi 1-4 | Commenti al corso; Le parole più usate; Gli esiti dell'appello; Il verbale d'esame |
| Esercizi 5-8 | Il registro delle spese; Il sondaggio in JSON; Un appello con errori; Configurazione in JSON |
| Challenge a scelta | Mercati e finanza: Il portafoglio: prezzi da file; Sport: Il campionato: tempi da file; Imprese e marketing: Il negozio online: ordini da file; Salute e scienza: Lo studio clinico: misure da file; Caso e probabilità: Il tavolo da gioco: lanci da file |
| Soluzioni | All'inizio della lezione T20 |

---

### 🖥️ L10 — NumPy e Pandas

**Prerequisiti frontali:** T20

| Attività | Descrizione |
|----------|-------------|
| Esercizi 1-4 | I voti in un array; Le ore di studio; Altezze simulate; Rispondere a caso |
| Esercizi 5-8 | Il libretto in un DataFrame; Esplorare un CSV; Pulire un questionario; Gli esami del primo anno |
| Challenge a scelta | Mercati e finanza: Il portafoglio simulato; Sport: La gara simulata; Imprese e marketing: Un mese di vendite; Salute e scienza: Lo studio simulato; Caso e probabilità: Dadi e porte |
| Soluzioni | All'inizio del laboratorio L11 |

---

### 🖥️ L11 — Visualizzazione e progetto riepilogativo

**Prerequisiti frontali:** T20

| Attività | Descrizione |
|----------|-------------|
| Esercizi 1-3 | Immatricolati e laureati; I voti dell'appello; Ore di studio e voto |
| Esercizi 4-6 | L'attesa in mensa; Il tragitto per l'università; Gennaio in due grafici |
| Challenge a scelta | Mercati e finanza: Due mesi di borsa; Sport: Il passo gara; Imprese e marketing: Quattro mesi di ordini; Salute e scienza: L'effetto dell'integratore; Caso e probabilità: Il dado sospetto |
| Soluzioni | Pubblicate sul portale dopo il laboratorio |

**Nota:** il mini-progetto è un esercizio di sintesi che tocca tutto il percorso: dal pensiero computazionale (scomporre il problema) alle best practice (codice pulito e documentato), dalle strutture dati alle librerie.

---

## Schema riassuntivo

*Ordine reale di svolgimento, dall'orario ufficiale dell'Ateneo.*

| # | Data | Tipo | Contenuto | Aula |
|---|------|------|-----------|------|
| 1 | mer 30/09 | Frontale | **T00** Introduzione al corso + **T01** Informazione, bit e sistemi di numerazione | P1 - Ricci Curbastro |
| 2 | ven 02/10 | Frontale | **T02** Logica booleana e storia del calcolo | B - Complesso Piovego |
| 3 | mer 07/10 | Frontale | **T03** Architettura degli elaboratori | P1 - Ricci Curbastro |
| 4 | ven 09/10 | Frontale | **T06** Dal problema al programma | B - Complesso Piovego |
| 5 | mer 14/10 | Frontale | **T07** Primi passi in Python | P1 - Ricci Curbastro |
| 6 | ven 16/10 | Frontale | **T08** Operatori, I/O e strutture condizionali | B - Complesso Piovego |
| 7 | mer 21/10 | Frontale | **T09** Cicli | P1 - Ricci Curbastro |
| 8 | gio 22/10 | **Lab** | **L01** Ambiente Python, variabili, tipi e condizionali | SC140 |
| 9 | mer 28/10 | Frontale | **T10** Stringhe | P1 - Ricci Curbastro |
| 10 | gio 29/10 | **Lab** | **L02** Cicli e stringhe | SC140 |
| 11 | mer 04/11 | Frontale | **T11** Liste e tuple | P1 - Ricci Curbastro |
| 12 | ven 06/11 | — | *riserva* | B - Complesso Piovego |
| 13 | mer 11/11 | Frontale | **T12** Funzioni: fondamenti | P1 - Ricci Curbastro |
| 14 | gio 12/11 | **Lab** | **L03** Strutture dati | SC140 |
| 15 | mer 18/11 | — | *riserva* | P1 - Ricci Curbastro |
| 16 | gio 19/11 | **Lab** | **L04** Funzioni e modularità | SC140 |
| 17 | mer 25/11 | Frontale | **T13** Programmazione orientata agli oggetti | P1 - Ricci Curbastro |
| 18 | mer 02/12 | Frontale | **T04** Sistemi operativi e software di sistema | P1 - Ricci Curbastro |
| 19 | ven 04/12 | Frontale | **T14** Esercitazione: facsimile d'esame | B - Complesso Piovego |
| 20 | mer 09/12 | Frontale | **T15** Cicli annidati e ordinamento | P1 - Ricci Curbastro |
| 21 | gio 10/12 | **Lab** | **L05** Classi e oggetti | SC140 |
| 22 | mer 16/12 | Frontale | **T05** Rappresentazione dei dati | P1 - Ricci Curbastro |
| 23 | gio 17/12 | **Lab** | **L06** Cicli annidati e ordinamento | SC140 |
| 24 | mer 23/12 | — | *annullata* | P1 - Ricci Curbastro |
| 25 | gio 07/01 | **Lab** | **L07** Simulazione d'esame | SC140 |
| 26 | mer 13/01 | Frontale | **T16** Correzione della simulazione d'esame | P1 - Ricci Curbastro |
| 27 | gio 14/01 | **Lab** | **L08** Ripasso d'esame | SC140 |
