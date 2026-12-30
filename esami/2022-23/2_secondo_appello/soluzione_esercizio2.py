def commons(list_1, list_2):
    commons_list = []
    for element in list_1:
        if element in list_2:
            commons_list.append(element)
    return commons_list

def distinct_commons(list_1, list_2):
    distinct_list = []
    for element in list_1:
        if element in list_2 and element not in distinct_list:
            distinct_list.append(element)
    return distinct_list

def read_list():
    list = []
    for i in range(int(input("Lunghezza della lista: "))):
        list.append(int(input("Valore: ")))
    return list

def exercise2():
    list_1 = read_list()
    list_2 = read_list()
    print("Gli elementi comuni alle due liste, con ripetizioni, sono: ")
    print(commons(list_1, list_2))
    print("Gli elementi comuni alle due liste, senza ripetizioni, sono: ")
    print(distinct_commons(list_1, list_2))    

exercise2()
