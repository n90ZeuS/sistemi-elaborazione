import random

# 1. Scrivere una funzione random_melody che riceve in input un intero n e restituisce una lista composta di n note
# scelte casualmente tra i possili valori 'Do', 'Re', 'Mi', 'Fa', 'Sol', 'La', 'Si'.
def random_melody(n):
    melody = []
    VALUES = ('Do', 'Re', 'Mi', 'Fa', 'Sol', 'La', 'Si')
    for i in range(n):
        melody.append(random.choice(VALUES))
    return melody

# 2.Scrivere una funzione is_melody_cointained che riceve in input due liste chiamate main_melody e sub_melody
# e restituisce True se la lista main_melody contiene tutti gli elementi della lista sub_melody, False diversamente.
def is_melody_contained(main_melody, sub_melody):
    for note in sub_melody:
        if note not in main_melody:
            return False
    return True
        
# 3.Scrivere una funzione di collaudo exercise2 che:
def exercise2():
    # a) chiede all’utente la lunghezza della melodia principale e la lunghezza della melodia da ricercare
    # b) genera casualmente la melodia principale e la melodia da ricercare, usando le lunghezze espresse dall’utente al punto a
    main_melody = random_melody(int(input("Lunghezza della melodia principale: ")))
    sub_melody = random_melody(int(input("Lunghezza della melodia da ricercare: ")))
    
    # c) mostra a video la melodia principale
    print("Melodia principale: ")
    print(main_melody)
    
    #d) mostra a video la melodia da ricercare
    print("Melodia da ricercare: ")
    print(sub_melody)    

    # e) Dire se tutte le note contenute nella melodia da ricercare sono presenti nella melodia principale
    if is_melody_contained(main_melody, sub_melody):
        print("La melodia principale contiene la melodia ricercata")
    else:
        print("La melodia ricercata non è stata trovata")
        
exercise2()