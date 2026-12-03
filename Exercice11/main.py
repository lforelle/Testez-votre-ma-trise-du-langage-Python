class BankAccount:
    """représente un compte bancaire."""
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        """pour déposer de l'argent sur le compte"""
        try:
            self.amount = float(amount)
            self.balance = self.balance + self.amount
        except ValueError:
            print("Le montant doit être numerique")
            return

    def withdraw(self, amount):
        """pour retirer de l'argent du compte"""
        try:
            self.amount = amount
            while self.balance < self.amount:
                print(f"Le solde du compte est insuffisant."
                      f"Le retrait maximum est de {self.balance}")
                self.amount = int(input("Montant du retrait: "))
                continue
            self.balance = self.balance - self.amount

        except ValueError:
            print("Le montant doit être numerique")
            return

    def display_balance(self):
        """pour afficher le solde et le nom du propriétaire du compte"""
        print(f"\nDetenteur du compte: {self.account_holder}")
        print(f"Montant total: {self.balance}")


compte1 = BankAccount("Henry", 2000)
compte1.display_balance()
deposit1 = input("Montant du depot: ")
compte1.deposit(deposit1)
compte1.display_balance()
withdraw1 = int(input("Montant du retrait: "))
compte1.withdraw(withdraw1)
compte1.display_balance()
withdraw2 = int(input("Montant du retrait: "))
compte1.withdraw(withdraw2)
compte1.display_balance()
