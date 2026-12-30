# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 12/02/2024 - Esercizio 2


def create_todo_list():
    """
    Crea una todo-list ordinata alfabeticamente senza usare sort().
    Algoritmo:
    - La lista parte vuota
    - Ogni nuovo elemento viene inserito nella posizione corretta
      confrontandolo con quelli già presenti
    - L'inserimento ordinato mantiene la lista sempre ordinata
    """
    todo = []

    while True:
        task = input("Inserisci un'attività (STOP per terminare): ")

        if task == "STOP":
            break

        inserted = False

        # Inserimento ordinato
        for i in range(len(todo)):
            if task < todo[i]:
                todo.insert(i, task)
                inserted = True
                break

        # Se non inserito prima, va in fondo
        if not inserted:
            todo.append(task)

    return todo


def exercise2():
    """
    Funzione di collaudo dell'esercizio 2.
    """
    todo_list = create_todo_list()

    print("\n--- TODO LIST ---")
    for i in range(len(todo_list)):
        print(f"{i + 1}. {todo_list[i]}")


exercise2()
