def read_list(): 
    student_list=[]
    n=int(input('Numero di studenti da inserire nella lista:'))
    for i in range(n):
        student_list.append(input(f"Nominativo studente n.{i+1}:"))
    return student_list

def merge(list1, list2):
    # Prendo l'intera lista 1
    merged_list=list1
    # Scorro tutti gli elementi di lista 2
    for i in list2:
        # se l'elemento corrente non è ancora presente nella lista unione
        if i not in merged_list:
            # allora lo aggiungo
            merged_list.append(i)
    # a questo punto ho controllato gli elementi di entrambe le liste e posso ritornare
    return merged_list


def exercise2():
    list1 = read_list()
    list2 = read_list()
    print('Unione:', merge(list1, list2))
    
def merge3(list1, list2, list3):
    # Unisco list1 e list2, poi unisco il risultato con list3
    return merge(merge(list1, list2), list3)

    #è la versione compatta di:
    #list_1_2 = merge(list1, list2)
    #return merge(list_1_2, list3)

#esercizio di collaudo
def exercise2b():
    list1= read_list()
    list2= read_list()
    list3= read_list()
    print('Unione:', merge3(list1, list2, list3))
    
exercise2()    
exercise2b()