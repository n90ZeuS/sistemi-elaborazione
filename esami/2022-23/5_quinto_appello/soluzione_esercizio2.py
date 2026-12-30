import random

def dice_list(n):
    if n <= 0:
        return []
    return [random.randint(1, 6) for _ in range(n)]

def count(rolls):
    count_list = [0] * 6
    for roll in rolls:
        count_list[roll - 1] += 1
    return count_list

def frequency(rolls):
    count_list = count(rolls)
    total_rolls = len(rolls)
    return [count / total_rolls for count in count_list]

def exercise2():
    n = int(input("Inserisci il numero di lanci di dado da effettuare: "))
    rolls = dice_list(n)
    print(f"Risultato dei lanci di dado: {rolls}")
    
    count_result = count(rolls)
    print(f"Conteggio delle facce: {count_result}")
    
    frequency_result = frequency(rolls)
    print(f"Frequenza delle facce: {frequency_result}")

exercise2()

