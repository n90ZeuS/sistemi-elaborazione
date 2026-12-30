# Cognome Nome
# Sistemi di Elaborazione 1 - 07/02/2025

import random


class Delivery:
    """
    Classe che rappresenta una consegna.
    """

    def __init__(self, product, courier, quantity, unit_price):
        self.product = product
        self.courier = courier
        self.quantity = quantity
        self.unit_price = unit_price

    def total_price(self):
        """
        Calcola il prezzo totale della consegna.
        """
        return self.quantity * self.unit_price

    def apply_discount(self, discount_percentage):
        """
        Applica uno sconto percentuale al prezzo unitario.
        """
        self.unit_price = self.unit_price * (1 - discount_percentage / 100)

    def __repr__(self):
        """
        Rappresentazione testuale della consegna.
        """
        return (f"Articolo: {self.product}, "
                f"Corriere: {self.courier}, "
                f"Prezzo: {self.unit_price:.2f}$, "
                f"Quantità: {self.quantity}, "
                f"Totale: {self.total_price():.2f}$")


def generate_deliveries():
    """
    Genera e restituisce una lista di 10 consegne casuali.
    """
    products = ["Laptop", "Phone", "Book", "Headphones"]
    couriers = ["DHL", "UPS", "FedEx"]

    deliveries = []

    for _ in range(10):
        product = random.choice(products)
        courier = random.choice(couriers)
        quantity = random.randint(1, 100)
        price = random.uniform(1.00, 1000.00)

        deliveries.append(Delivery(product, courier, quantity, price))

    return deliveries


def get_delivery_by_courier(delivery_list, courier):
    """
    Restituisce le consegne di uno specifico corriere
    con prezzo totale >= 100$.
    """
    result = []

    for delivery in delivery_list:
        if delivery.courier == courier and delivery.total_price() >= 100:
            result.append(delivery)

    return result


def exercise1():
    """
    Funzione di collaudo.
    """
    deliveries = generate_deliveries()

    print("TUTTE LE CONSEGNE:\n")
    for d in deliveries:
        print(d)

    couriers = ["DHL", "UPS", "FedEx"]
    print("\nCORRIERI DISPONIBILI:")
    for c in couriers:
        print("-", c)

    chosen = input("\nScegli un corriere: ")

    print(f"\nCONSEGNE DI {chosen} >= 100$:\n")
    filtered = get_delivery_by_courier(deliveries, chosen)
    for d in filtered:
        print(d)

    # Applica uno sconto casuale tra 10% e 50%
    for d in deliveries:
        discount = random.randint(10, 50)
        d.apply_discount(discount)

    print(f"\nDOPO LO SCONTO - CONSEGNE DI {chosen} >= 100$:\n")
    filtered = get_delivery_by_courier(deliveries, chosen)
    for d in filtered:
        print(d)


exercise1()
