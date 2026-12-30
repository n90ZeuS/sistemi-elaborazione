# Cognome Nome
# Sistemi di Elaborazione 1 - Matricole dispari
# Esame 12/02/2024 - Esercizio 1

import random


class Singer:
    """
    Classe che modella un cantante in gara a Sanremo.
    """

    def __init__(self, name, song, vote_public, vote_web, vote_radio):
        self.name = name
        self.song = song
        self.vote_public = vote_public
        self.vote_web = vote_web
        self.vote_radio = vote_radio

    def total_vote(self):
        """
        Calcolo del voto complessivo:
        34% pubblico, 33% web, 33% radio.
        """
        return (self.vote_public * 0.34 +
                self.vote_web * 0.33 +
                self.vote_radio * 0.33)

    def __repr__(self):
        """
        Rappresentazione testuale del cantante.
        """
        return (f"Cantante: {self.name}, Brano: {self.song}, "
                f"Voti: {self.vote_public}, {self.vote_web}, {self.vote_radio}, "
                f"Voto complessivo: {self.total_vote():.2f}")


def register_singer():
    """
    Costruisce un oggetto Singer.
    Nome cantante e brano sono inseriti dall'utente,
    i voti sono generati casualmente tra 50 e 200.
    """
    name = input("Inserisci il nome del cantante: ")
    song = input("Inserisci il nome del brano: ")

    vote_public = random.randint(50, 200)
    vote_web = random.randint(50, 200)
    vote_radio = random.randint(50, 200)

    return Singer(name, song, vote_public, vote_web, vote_radio)


def get_top_3(singers):
    """
    Restituisce i primi tre cantanti in classifica
    SENZA ordinare la lista in ingresso.
    Algoritmo: selezione iterativa dei massimi.
    """
    top = []

    for singer in singers:
        inserted = False

        # Inserimento ordinato nella lista top (max 3 elementi)
        for i in range(len(top)):
            if singer.total_vote() > top[i].total_vote():
                top.insert(i, singer)
                inserted = True
                break

        if not inserted and len(top) < 3:
            top.append(singer)

        # Manteniamo solo i primi tre
        if len(top) > 3:
            top.pop()

    return top


def exercise1():
    """
    Funzione di collaudo dell'esercizio 1.
    """
    n = int(input("Quanti cantanti vuoi inserire? "))
    singers = []

    for _ in range(n):
        s = register_singer()
        singers.append(s)

    print("\n--- Cantanti inseriti ---")
    for s in singers:
        print(s)

    top3 = get_top_3(singers)

    print("\n--- TOP 3 ---")
    for s in top3:
        print(s)


exercise1()
