class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_details(self):
        print(f"Nom: {self.name} / Age: {self.age}ans")


class Employee(Person):
    def __init__(self, name, age, salary):
        self.salary = salary
        super().__init__(name, age)

    def display_details(self):
        """Affiche les détails de l'employé, y compris son salaire."""
        print(f"Nom: {self.name} / Age: {self.age}ans / Salaire: {self.salary}€")


person1 = Person("Henry", 35)
person1.display_details()
person2 = Employee("Dupont", 57, 3700)
person2.display_details()
