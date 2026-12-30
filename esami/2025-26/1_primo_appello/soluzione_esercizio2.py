import random


def random_age_list(n):
    ages = []
    for _ in range(n):
        ages.append(random.randint(0, 100))
    return ages


def count_age_ranges(age_list):
    ranges = [0, 0, 0]

    for age in age_list:
        if age < 40:
            ranges[0] += 1
        elif age <= 65:
            ranges[1] += 1
        else:
            ranges[2] += 1

    return ranges


def most_common_range(age_list):
    counts = count_age_ranges(age_list)
    labels = ["Giovani", "Adulti", "Anziani"]

    max_value = counts[0]
    for value in counts:
        if value > max_value:
            max_value = value

    result = []
    for i in range(3):
        if counts[i] == max_value:
            result.append(labels[i])

    return result


def exercise2():
    n = int(input("Inserisci il numero di persone: "))

    ages = random_age_list(n)
    print("\nLista età:", ages)

    ranges = count_age_ranges(ages)
    print("Conteggio fasce:", ranges)

    common = most_common_range(ages)
    print("Fascia/e più frequente/i:", common)
