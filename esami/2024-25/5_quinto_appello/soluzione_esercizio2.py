# Cognome Nome
# Sistemi di Elaborazione 1 - 25/06/2025

import random

def generate_grades(n):
    """
    Genera una lista di n voti casuali tra 18 e 30.
    """
    grades = []
    for _ in range(n):
        grades.append(random.randint(18, 30))
    return grades


def count_pass_fail(grades):
    """
    Conta il numero di voti insufficienti (<18) e sufficienti (>=18).
    """
    fail = 0
    success = 0
    for grade in grades:
        if grade < 18:
            fail += 1
        else:
            success += 1
    return [fail, success]


def best_grade(grades):
    """
    Restituisce il voto più alto nella lista.
    """
    max_grade = grades[0]
    for grade in grades[1:]:
        if grade > max_grade:
            max_grade = grade
    return max_grade


def exercise2():
    """
    Funzione di collaudo.
    """
    n = int(input("Inserisci il numero di voti da generare: "))
    grades = generate_grades(n)

    print("\nLISTA DEI VOTI GENERATI:")
    print(grades)

    pass_fail = count_pass_fail(grades)
    print("\nNumero di voti insufficienti e sufficienti:")
    print(pass_fail)

    best = best_grade(grades)
    print("\nVoto massimo:")
    print(best)


exercise2()
