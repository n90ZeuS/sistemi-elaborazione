import random
# NOME COGNOME MATRICOLA (GRAZIE)
def compare_sums_2(list_a, list_b):
    sum_a = 0
    sum_b = 0
    # IPOTIZZO CHE LE LISTE SIANO DELLA STESSA LUNGHEZZA
    n = len(list_a)
    # Calcolo la somma delle due liste
    for i in range(n):
        sum_a += list_a[i]
        sum_b += list_b[i]

    if sum_a > sum_b:
        return 1
    elif sum_a < sum_b:
        return -1
    else:
        return 0
    
def compare_sums(list_a, list_b):
    sum_a = 0
    sum_b = 0
    # funziona ma non consentito dal testo:
    # sum_a = sum(list_a)

    for a in list_a:
        sum_a += a

    for b in list_b:
        sum_b += b

    if sum_a > sum_b:
        return 1
    elif sum_a < sum_b:
        return -1
    else:
        return 0
    
def find_max_difference(numbers):
    n = len(numbers)
    max_diff = 0
    for i in range(n-1):
        for j in range(i+1,n):
            diff = abs(numbers[i]-numbers[j])
            # la differenza appena calcolata
            # è maggiore della massima finora trovata?
            if diff > max_diff:
                max_diff = diff
    return max_diff

def find_max_difference_smart(numbers):
    max = float('-inf') 
    # alternativa poteva essere:
    # max = numbers[0]
    min = float('inf')
    for value in numbers:
        if value > max:
            max = value
        if value < min:
            min = value
    return max - min

def exercise2():
    list_a = []
    list_b = []
    for i in range(8):
        list_a.append(random.randint(-20,20))
        list_b.append(random.randint(-20,20))
    print("Lista A:")
    print(list_a)
    print("Lista B:")
    print(list_b)
    result = compare_sums(list_a, list_b)
    if result == 1:
        print("Vince la lista a")
    elif result == -1:
        print("Vince la lista b")
    else:
        print("Le somme di equivalgono")

    list_c = []
    for i in range(10):
        list_c.append(random.randint(0,100))

    max_diff = find_max_difference_smart(list_c)
    print("La differenza massima della lista:")
    print(list_c)
    print(f'è : {max_diff}')

exercise2()