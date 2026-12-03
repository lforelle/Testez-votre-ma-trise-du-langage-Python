class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __repr__(self):
        return f"(title={self.title}, author={self.author}, year={self.year})"


class Library:
    """Une bibliothèque contient plusieurs livres identifiés par un titre,
    un auteur et une année de publication. La liste des livres dispo dans
    la bibliotheque ou empruntés peut être affichée"""

    def __init__(self):
        self.books = []
        self.borrow_books = []

    def add_book(self, book):
        """Ajoute un livre à la bibliothèque"""

        self.books.append(book)
        print(f"*** Livre: '{book.title}' ajouté dans la bibliothèque ***")

    def remove_book(self, book_title, book_to_remove=True):
        """Supprime un livre de la bibliothèque en utilisant le titre du livre"""

        book_found = False
        index = 0

        while index < len(self.books):
            book = self.books[index]

            if book.title == book_title:
                book_found = True
                num_index = self.books.index(book)
                if book_to_remove:
                    print(f"Suppression du livre: {book_title}")
                    del self.books[num_index]
                    print("==> Livre supprimé\n")
                else:
                    self.books.pop(num_index)
                    print(f"==> Livre: '{book_title}' retiré de la bibliothèque\n")
                    return book
            else:
                index += 1

        if book_found is False:
            print("==> Le livre n'existe pas dans la bibliotheque !")

    def borrow_book(self, book_title, book_to_remove=False):
        """Emprunte un livre de la bibliothèque en utilisant le titre du livre"""

        print(f"Emprunt du livre: {book_title}")
        book = self.remove_book(book_title, book_to_remove)
        self.borrow_books.append(book)

    def return_book(self, book_title):
        """Rend un livre emprunté à la bibliothèque en utilisant le titre du livre"""

        print("Retour de livre dans la bibliothèque:")
        for book in self.borrow_books:
            if book.title == book_title:
                self.books.append(book)
                self.borrow_books.remove(book)
                print(f"==> Livre: {book_title} - {book.author} "
                      f"retourné dans la bibliothèque\n")
            else:
                print("Livre inconnu !")

    def available_books(self):
        """Renvoie une liste contenant les titres des livres dispo en rayon"""

        print("Liste des livres disponibles dans la bibliothèque:")
        for index, book in enumerate(self.books):
            print(f"   {index} => '{book.title} - {book.author} ({book.year})'")

    def borrowed_books(self):
        """Renvoie une liste contenant les titres des livres empruntés à la
        bibliothèque."""

        print("Liste des livres empruntés:")
        if self.borrow_books:
            for index, book in enumerate(self.borrow_books):
                print(f"   {index} => '{book.title} - {book.author} ({book.year})'")
        else:
            print("==> Aucun livre emprunté à la bibliotheque !")


library = Library()
livre1 = Book("Intuitio", "Gounelle", 2024)
livre2 = Book("La formule de dieu", "JR.Dos Santos", 2005)
livre3 = Book("Alive", "S.Sigler", 2020)

# Ajout des livres dans la bibliotheque
library.add_book(livre1)
library.add_book(livre2)
library.add_book(livre3)
print()

# Liste des livres dans la bibliotheque
library.available_books()
print()

# Suppression de livre
library.remove_book("Alive")
library.available_books()
print()

# Emprunt de livre
library.borrow_book("Intuitio", book_to_remove=False)
library.borrowed_books()
print()
library.available_books()
print()

# Retour de livre dans la bibliotheque
library.return_book("Intuitio")
library.available_books()
print()
library.borrowed_books()
print()
