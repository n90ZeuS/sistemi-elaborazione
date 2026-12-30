# Cognome Nome
# Sistemi di Elaborazione 1 - 15/07/2025

import random

class Course:
    """
    Classe che rappresenta un corso online.
    """
    def __init__(self, titolo, durata, prezzo):
        self.titolo = titolo
        self.durata = durata  # in ore
        self.prezzo = prezzo  # in euro

    def hourly_rate(self):
        """
        Calcola il prezzo orario del corso.
        """
        return self.prezzo / self.durata

    def __repr__(self):
        """
        Rappresentazione testuale del corso.
        """
        return (f"Titolo: {self.titolo}, Durata: {self.durata} ore, "
                f"Prezzo: {self.prezzo:.2f}€, Prezzo orario: {self.hourly_rate():.2f}€")


def generate_courses():
    """
    Genera 10 corsi con valori casuali.
    """
    titles = ["Python Base", "Data Science", "Web Development", "Machine Learning", "Cybersecurity"]
    courses = []

    for _ in range(10):
        titolo = random.choice(titles)
        durata = random.randint(10, 60)
        prezzo = durata * random.uniform(5, 10)  # prezzo proporzionale alle ore
        courses.append(Course(titolo, durata, prezzo))

    return courses


def filter_courses_by_duration(course_list, min_hours, max_hours):
    """
    Filtra i corsi con durata compresa tra min_hours e max_hours.
    """
    result = []
    for course in course_list:
        if min_hours <= course.durata <= max_hours:
            result.append(course)
    return result


def filter_courses_by_price(course_list, max_price):
    """
    Filtra i corsi con prezzo minore o uguale a max_price.
    """
    result = []
    for course in course_list:
        if course.prezzo <= max_price:
            result.append(course)
    return result


def filter_courses(course_list, min_hours, max_hours, max_price):
    """
    Filtra i corsi usando sia durata che prezzo.
    """
    filtered_duration = filter_courses_by_duration(course_list, min_hours, max_hours)
    filtered_final = filter_courses_by_price(filtered_duration, max_price)
    return filtered_final


def exercise1():
    """
    Funzione di collaudo.
    """
    courses = generate_courses()

    print("TUTTI I CORSI:\n")
    for course in courses:
        print(course)

    min_hours = int(input("\nDurata minima (ore): "))
    max_hours = int(input("Durata massima (ore): "))
    max_price = float(input("Prezzo massimo (€): "))

    print("\nCORSI PER DURATA:")
    for course in filter_courses_by_duration(courses, min_hours, max_hours):
        print(course)

    print("\nCORSI PER PREZZO:")
    for course in filter_courses_by_price(courses, max_price):
        print(course)

    print("\nCORSI PER DURATA E PREZZO:")
    for course in filter_courses(courses, min_hours, max_hours, max_price):
        print(course)


exercise1()
