
class Account:
    def __init__(self, username, balance):
        self.username = username 
        self.balance = balance
        # uso una lista per registrare tutti i movimenti
        # la lista inizialmente conterrà un solo elemento
        # corrispondente al primo versamento: [balance]
        self.movements = [balance]

     def deposit(self, amount):
        self.balance += amount
        self.movements.append(amount)
    
      def pay(self, amount):
      	# Se il costo è coperto, effettuo il pagamento
        if (self.balance >= amount):
            self.balance -= amount
            self.movements.append(-amount)
            return True # e notifico il chiamante del successo
        return False # o insuccesso
   
    def __repr__(self):
        return f"Username: {self.username}, Balance: {self.balance}, Movements: {self.movements}"

  
def exercise1():
	# interagisco con l'utente per ottenere i dati per la creazione dell'account
    username=input('Proprietario account:')
    balance=float(input('Deposito iniziale:'))
    # creo effettivamente l'account
    account=Account(username, balance)
    
    # quindi lo mostro
    print(account)

    # effettuo quattro opperazioni di versamento interagendo con l'utente
    for i in range(4):
        account.deposit(float(input('Quantità da depositare:')))

    # effettuo quattro pagamenti interagendo con l'utente
    for i in range(4):
        account.pay(float(input('Quantità da pagare:')))

    # mostro nuovamente l'account, per vedere l'esito delle operazioni
    print(account)
    
exercise1()