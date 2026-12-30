# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 20/01/2025

import random


class Exam:
    """
    Classe che rappresenta l'esito di un esame universitario.
    """

    def __init__(self, name, written_score, theory_score, year):
        self.name = name
        self.written_score = written_score
        self.theory_score = theory_score
        self.year = year

    def total_score(self):
        """
        Calcola la media tra scritto e orale arrotondata per difetto.
        """
        return (self.written_score + self.theory_score) // 2

    def is_sufficient(self):
        """
        Un esame è sufficiente se:
        - la media è >= 18
        - scritto >= 18
        - orale >= 18
        """

        if self.total_score() >= 18 and \
           self.written_score >= 18 and \
           self.theory_score >= 18:
            return True
        else:
            return False

    def is_sufficient_str(self):
        """
        Restituisce 'Sì' o 'No' in base all'esito dell'esame.
        """
        if self.is_sufficient():
            return "Sì"
        else:
            return "No"

    def __repr__(self):
        """
        Rappresentazione testuale dell'esame.
        """
        return (f"Nome: {self.name}, "
                f"Scritto: {self.written_score}, "
                f"Orale: {self.theory_score}, "
                f"Media: {self.total_score()}, "
                f"Superato: {self.is_sufficient_str()}")


def generate_exams():
    """
    Genera e restituisce una lista di 5 esami con valori casuali.
    """
    exams = []

    names = [
        "Sistemi di Elaborazione 1",
        "Analisi 1",
        "Fisica",
        "Programmazione",
        "Algebra Lineare"
    ]

    for name in names:
        written = random.randint(0, 30)
        theory = random.randint(0, 30)
        year = random.randint(1, 3)

        exams.append(Exam(name, written, theory, year))

    return exams


def get_sufficient_by_year(exam_list, year):
    """
    Restituisce la lista degli esami sufficienti
    appartenenti all'anno specificato.
    """
    result = []

    for exam in exam_list:
        if exam.year == year and exam.is_sufficient():
            result.append(exam)

    return result


def order_by_score(exam_list):
    """
    Restituisce la lista ordinata per punteggio decrescente
    senza usare sort().
    Algoritmo: selection sort.
    """
    ordered = exam_list.copy()
    n = len(ordered)

    for i in range(n):
        max_index = i
        for j in range(i + 1, n):
            if ordered[j].total_score() > ordered[max_index].total_score():
                max_index = j

        temp = ordered[i]
        ordered[i] = ordered[max_index]
        ordered[max_index] = temp

    return ordered


def find_max(exam_list):
    """
    Restituisce l'esame (o la lista di esami)
    con punteggio massimo.
    """

    ordered = order_by_score(exam_list)
    max_score = ordered[0].total_score()

    result = []

    for exam in ordered:
        if exam.total_score() == max_score:
            result.append(exam)

    if len(result) == 1:
        return result[0]
    else:
        return result


def exercise1():
    """
    Funzione di collaudo per esercizio 1 e 2.
    """
    exams = generate_exams()

    print("TUTTI GLI ESAMI:\n")
    for exam in exams:
        print(exam)

    for year in [1, 2, 3]:
        print(f"\nESAMI SUFFICIENTI DEL {year}° ANNO")
        sufficient = get_sufficient_by_year(exams, year)
        for exam in sufficient:
            print(exam)

    print("\nESAMI ORDINATI PER PUNTEGGIO DECRESCENTE:\n")
    ordered = order_by_score(exams)
    for exam in ordered:
        print(exam)

    print("\nESAMI CON PUNTEGGIO MASSIMO:\n")
    max_exams = find_max(exams)

    if isinstance(max_exams, list):
        for exam in max_exams:
            print(exam)
    else:
        print(max_exams)


exercise1()
