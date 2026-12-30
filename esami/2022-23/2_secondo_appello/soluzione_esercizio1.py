import random

class Book:
    def __init__(self, title, genre, pages):
        self.title = title
        self.genre = genre
        self.pages = pages
        self.current_page = 0

    def read(self, num_pages):
        self.current_page = min(self.current_page + num_pages, self.pages)

    def percentage(self):
        return self.current_page * 100 / self.pages
    
    def is_finished(self):
        return self.current_page >= self.pages
    
    def __repr__(self):
        return f'Titolo: {self.title}, Genere: {self.genre}, Pagine: {self.pages}, Completamento: {round(self.percentage(), 2)}%'

def process_random_book(books):
    if len(books) == 0:
        return None
    index = random.randint(0, len(books)-1)
    book = books[index]
    pages_n = random.randint(10, 50)
    book.read(pages_n)
    return book
    
def read_book():
    title = input("Titolo: ")
    genre = random.choice(("Giallo", "Fantasy", "Thriller", "Saggio"))
    pages = random.randint(80, 900)
    return Book(title, genre, pages)

def read_book_list():
    books_n = int(input("Quanti libri vuoi inserire? "))
    books = []
    for i in range(books_n):
        book = read_book()
        books.append(book)
    return books

def filter_books_by_genre(books, genre):
    filtered_books = []
    for book in books:
        if book.genre == genre and not book.is_finished():
            filtered_books.append(book)
    return filtered_books

def exercise1():
    books = read_book_list()
    yellow_books = filter_books_by_genre(books, 'Giallo')
    if len(yellow_books) == 0:
        print("Nessun libro Giallo trovato")
    for i in range(10):
        print(process_random_book(yellow_books))

exercise1()