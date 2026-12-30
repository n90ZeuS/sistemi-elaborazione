import random

class Car:
    def __init__(self, model, km, selling_price):
        self.model = model
        self.km = km
        self.selling_price = selling_price

    def register_km(self, additional_km):
        self.km += additional_km

    def current_value(self):
        depreciation_rate = 0.10
        depreciation_per_1000_km = (self.selling_price * depreciation_rate) / 1000
        value = self.selling_price - (depreciation_per_1000_km * (self.km // 1000))
        return max(value, 0)

    def __str__(self):
        return f"Modello: {self.model}, Km percorsi: {self.km:.2f}, Prezzo: {self.selling_price:.2f}€, Valore attuale: {self.current_value():.2f}€"

def exercise1():
    model = input("Inserisci il modello dell'auto: ")
    selling_price = float(input("Inserisci il valore di acquisto dell'auto (in euro): "))
    car = Car(model, 0, selling_price)

    for _ in range(12):
        km_this_month = random.randint(0, 500)
        car.register_km(km_this_month)

    print(car)

exercise1()

