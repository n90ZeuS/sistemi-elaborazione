# Cognome Nome
# Sistemi di Elaborazione 1

import random

class Food:
    """
    Classe che rappresenta un alimento.
    """
    def __init__(self, name, carbos, proteins, fats):
        self.name = name
        self.carbos = carbos
        self.proteins = proteins
        self.fats = fats

    def calories(self):
        """
        Calcola le calorie totali dell'alimento.
        """
        return self.carbos * 4 + self.proteins * 4 + self.fats * 9

    def __repr__(self):
        """
        Rappresentazione testuale dell'alimento.
        """
        return (f"Alimento: {self.name}, Carboidrati: {self.carbos}g, "
                f"Proteine: {self.proteins}g, Grassi: {self.fats}g, "
                f"Calorie: {self.calories():.1f} kcal")


def generate_foods():
    """
    Genera una lista di 10 alimenti con valori casuali.
    """
    names = ["Pasta", "Riso", "Carne", "Pesce", "Pane"]
    foods = []

    for _ in range(10):
        name = random.choice(names)
        carbos = round(random.uniform(0, 100), 1)
        proteins = round(random.uniform(0, 50), 1)
        fats = round(random.uniform(0, 30), 1)
        foods.append(Food(name, carbos, proteins, fats))

    return foods


def filter_by_calories(food_list, max_calories):
    """
    Filtra gli alimenti con calorie <= max_calories.
    """
    result = []
    for food in food_list:
        if food.calories() <= max_calories:
            result.append(food)
    return result


def filter_by_proteins(food_list, min_proteins):
    """
    Filtra gli alimenti con proteine >= min_proteins.
    """
    result = []
    for food in food_list:
        if food.proteins >= min_proteins:
            result.append(food)
    return result


def exercise1():
    """
    Funzione di collaudo.
    """
    foods = generate_foods()

    print("ALIMENTI GENERATI:\n")
    for food in foods:
        print(food)

    max_calories = float(input("\nInserisci il numero massimo di calorie: "))
    min_proteins = float(input("Inserisci il numero minimo di proteine: "))

    print("\nALIMENTI CON CALORIE <= ", max_calories)
    for food in filter_by_calories(foods, max_calories):
        print(food)

    print("\nALIMENTI CON PROTEINE >= ", min_proteins)
    for food in filter_by_proteins(foods, min_proteins):
        print(food)


exercise1()
