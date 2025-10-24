from datetime import datetime, timedelta
from abc import ABC, abstractmethod

# ---------------- Base Abstract Class ----------------
class Person(ABC):
    def __init__(self, name, member_id):
        self.name = name
        self.__member_id = member_id   # encapsulation (private)

    @property
    def member_id(self):
        return self.__member_id

    @abstractmethod
    def get_role(self):
        pass

    def __str__(self):
        return f"{self.get_role()}: {self.name} (ID: {self.__member_id})"



class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.__isbn = isbn  # encapsulated
        self.is_borrowed = False

    @property
    def isbn(self):
        return self.__isbn

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.title} by {self.author} | ISBN: {self.__isbn} | {status}"

class Member(Person):
    def __init__(self, name, member_id):
        super().__init__(name, member_id)
        self.borrowed_books = []

    def borrow(self, book, library):
        if not book.is_borrowed:
            book.is_borrowed = True
            due_date = datetime.now() + timedelta(days=14)
            self.borrowed_books.append((book, due_date))
            library.transactions.append(Transaction(self, book, "Borrow", due_date))
            print(f"{self.name} borrowed '{book.title}'. Due on {due_date.date()}.")
        else:
            print(f"Sorry, '{book.title}' is already borrowed.")

    def return_book(self, book, library):
        for b, due in self.borrowed_books:
            if b == book:
                book.is_borrowed = False
                self.borrowed_books.remove((b, due))
                library.transactions.append(Transaction(self, book, "Return", datetime.now()))
                print(f"{self.name} returned '{book.title}'.")
                return
        print(f"{self.name} does not have '{book.title}' borrowed.")

    def get_role(self):
        return "Member"

class Librarian(Person):
    def __init__(self, name, member_id):
        super().__init__(name, member_id)

    def add_book(self, library, book):
        library.books.append(book)
        print(f"Book '{book.title}' added to library.")

    def remove_book(self, library, book):
        if book in library.books:
            library.books.remove(book)
            print(f"Book '{book.title}' removed from library.")
        else:
            print("Book not found in library.")

    def search_book(self, library, title):
        results = [book for book in library.books if title.lower() in book.title.lower()]
        return results

    def get_role(self):
        return "Librarian"

class Transaction:
    def __init__(self, member, book, action, date):
        self.member = member
        self.book = book
        self.action = action
        self.date = date

    def __str__(self):
        return f"{self.member.name} {self.action} '{self.book.title}' on {self.date.date()}"

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.transactions = []

    def __len__(self):
        return len(self.books)

    def __str__(self):
        return f"Library '{self.name}' has {len(self.books)} books."

    def show_transactions(self):
        print("=== Transaction History ===")
        for t in self.transactions:
            print(t)

if __name__ == "__main__":
    library = Library("City Library")

    librarian = Librarian("Alice", "L001")
    member1 = Member("Bob", "M001")

    b1 = Book("1984", "George Orwell", "12345")
    b2 = Book("To Kill a Mockingbird", "Harper Lee", "67890")

    librarian.add_book(library, b1)
    librarian.add_book(library, b2)

    print("\nLibrary Info:", library)

    member1.borrow(b1, library)
    member1.borrow(b2, library)
    member1.return_book(b1, library)

    print("\nSearch Results:", [str(book) for book in librarian.search_book(library, "1984")])

    library.show_transactions()
