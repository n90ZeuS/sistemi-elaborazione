import random

class Team:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def win(self):
        self.scores.append(3)  

    def tie(self):
        self.scores.append(1) 

    def lose(self):
        self.scores.append(0)  

    def total(self):
        return sum(self.scores) 

    def __str__(self):
        return f"Nome: {self.name}, Partite: {self.scores}, Punteggio: {self.total()}"

def exercise1():
    name = input("Inserisci il nome della tua squadra: ")   
    my_team = Team(name)

    for _ in range(10):                                    
        my_team_score = random.randint(0, 10)       
        other_team_score = random.randint(0, 10)

        if my_team_score > other_team_score:                
            my_team.win()                                   
        elif my_team_score == other_team_score:
            my_team.tie()
        else:
            my_team.lose()

    print(my_team)

                         
exercise1()
