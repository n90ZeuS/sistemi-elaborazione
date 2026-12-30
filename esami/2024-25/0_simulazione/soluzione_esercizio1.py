import random


class ProductStock:
    def __init__(self, name: str, unit_price: float, quantity: int, category: str):
        self.name = name
        self.unit_price = unit_price
        self.quantity = quantity
        self.category = category
    
    def stock_value(self) -> float:
        return self.unit_price * self.quantity
    
    def apply_discount(self, discount):
        # ipotesi
        # unit_price = 100€
        # discount = 20% (0.2)
        # prezzo scontato -> 80€
        # 100 * (1-0.2)
        # unit_price * (1-discount)
        self.unit_price = self.unit_price * (1-discount)

    def __repr__(self) -> str:
        return f"Nome: {self.name}, Prezzo Unitario: {round(self.unit_price, 2)}€, Quantità: {self.quantity}, Categoria: {self.category}, Valore Totale: {round(self.stock_value(), 2)}€"

def generate_products():
    NAMES = ["Smartphone", "Laptop", "Tablet", "TV", "Frigorifero", "Forno", "Cuffie", "Stampante", "Router", "Mouse"]
    CATEGORIES = ["Elettronica", "Elettrodomestici", "Informatica", "Audio", "Ufficio"]
    products = []
    for name in NAMES:
        unit_price = random.uniform(10, 1000)
        quantity = random.randint(1, 50)
        category = random.choice(CATEGORIES)
        product = ProductStock(name, unit_price, quantity, category)
        products.append(product)
    return products
    
def filter_by_category(product_list, category):
    filtered_list = []
    for product in product_list:
        if product.category == category:
            filtered_list.append(product)
    return filtered_list

def exercise1():
    # genero la lista casuale
    product_list = generate_products()
    # la mostro a video, elemento per elmento
    for product in product_list:
        print(product)
    # chiedo la categoria per poter filtrare la lsita
    category = input("Categoria di ricerca: ")
    # ottengo la lista filtrata per categoria
    filtered_list = filter_by_category(product_list, category)
    # mostro la lista così ottenuta
    for product in filtered_list:
        print(product)

exercise1()