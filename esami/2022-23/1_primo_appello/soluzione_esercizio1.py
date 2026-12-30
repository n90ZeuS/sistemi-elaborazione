import random

# 1.Scrivere una classe Boxer che modella un pugile che vuole iscriveri ad un torneo
class Boxer:
    #2.In particolare si vogliono rappresentare due informazioni: name e weight che rappresentano
    # rispettivamenteil nome e il peso espresso in chilogrammi
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight
        
    # 3. La classe deve implementare un metodo category in grado di calcolare 
    # la categoria di appartenenza del pugile tra “Piuma”, “Medi” e “Massimi”
    def category(self):
        #  secondo le seguenti regole:
        if self. weight < 60:
            # Piuma: il peso del pugile è inferiore a 60 kg
            return 'Piuma'
        if self.weight < 75:
            # Medi: il peso del pugile è compreso tra 60 kg (inclusi) e 75kg(esclusi)
            return 'Medi'
        # Massimi: il peso del pugile è uguale o superiore a 75kg
        return 'Massimi'
        
    # 4. Deve inoltre essere possibile stampare a video un oggetto della classe Boxer. 
    def __repr__(self):
        #Prendendo per esempio un pugile chiamato Tyson del peso di 65KG, il risultato a video dovrà essere:
	# Nome: Tyson, Peso: 65 KG, Categoria: Medi
        return f'Nome: {self.name}, Peso: {self.weight} KG, Categoria: {self.category()}'
    
# 5.Scrivere una funzione read_boxer, priva di input, che chiede all’utente di inserire un nome
# e restituisce un oggetto della classe Boxer.
# Il boxer dovrà avere il nome fornito dall’utente e un peso generato
# casualmente nell’intervallo [40, 100], estremi inclusi.
def read_boxer():
    return Boxer(input("Nome: "), random.randint(40, 100))

# 6.Scrivere una funzione filter_by_category che riceve in input una lista di Boxer boxer_list e una stringa category 
def filter_by_category(boxer_list, category):
    filtered = []
    for boxer in boxer_list:
	# e restituisce la lista di tutti i pugili presenti in boxer_list che appartengono alla categoria category
        if boxer.category() == category:
            filtered.append(boxer)
    return filtered

def print_list(list_to_print):
    for element in list_to_print:
        print(element)
    
# 7.Scrivere una funzione di collaudo exercise1 che:
def exercise1():
    # a) chiede all'utente un numero intero n_boxer che rappresenta il numero di pugili da registrare al torneo
    n_boxer = int(input("Quanti pugili vuoi registrare? "))
  
    # b)chiede all'utente di inserire n_boxer pugili 
    boxer_list = []
    for i in range(n_boxer):
	# e costruisce una lista (di oggetti della classe Boxer) chiamata boxer_list
        boxer_list.append(read_boxer())
	
    # c)mostra a video uno dopo l’altro tutti i pugili registrati al torneo
    print("Boxer iscritti alla competizione:")
    print_list(boxer_list)
        
    # d)mostra a video uno dopo l’altro tutti i pugili della categoria “Medi”
    print("Boxer iscritti alla categoria dei pesi Medi:")
    print_list(filter_by_category(boxer_list, 'Medi'))
        
exercise1()