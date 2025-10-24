from datetime import datetime, timedelta

# ------------------ Book Class ------------------
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.__available = True   # private variable for encapsulation

    def borrow(self):
        if self.__available:
            self.__available = False
            return True
        return False

    def return_book(self):
        self.__available = True

    def is_available(self):
        return self.__available

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn})"

# ------------------ Member Class ------------------
class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book, library):
        if book.borrow():
            due_date = datetime.now() + timedelta(days=14)
            transaction = Transaction(self, book, due_date)
            self.borrowed_books.append(transaction)
            library.transactions.append(transaction)
            return f"{self.name} borrowed {book.title}, Due: {due_date.date()}"
        return f"{book.title} is not available."

    def return_book(self, book, library):
        for transaction in self.borrowed_books:
            if transaction.book == book:
                book.return_book()
                self.borrowed_books.remove(transaction)
                library.transactions.remove(transaction)
                return f"{self.name} returned {book.title}."
        return f"{self.name} did not borrow {book.title}."

    def __str__(self):
        return f"Member: {self.name} (ID: {self.member_id})"

# ------------------ Librarian Class ------------------
class Librarian(Member):
    def __init__(self, name, member_id, employee_id):
        super().__init__(name, member_id)
        self.employee_id = employee_id

    def add_book(self, library, book):
        library.books.append(book)
        return f"Book '{book.title}' added by Librarian {self.name}."

    def remove_book(self, library, isbn):
        for book in library.books:
            if book.isbn == isbn:
                library.books.remove(book)
                return f"Book '{book.title}' removed by Librarian {self.name}."
        return "Book not found."

# ------------------ Transaction Class ------------------
class Transaction:
    def __init__(self, member, book, due_date):
        self.member = member
        self.book = book
        self.due_date = due_date

    def __str__(self):
        return f"{self.member.name} borrowed {self.book.title}, Due: {self.due_date.date()}"

# ------------------ Library Class ------------------
class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.members = []
        self.transactions = []

    def search_book(self, keyword):
        results = [book for book in self.books 
                   if keyword.lower() in book.title.lower() 
                   or keyword.lower() in book.author.lower() 
                   or keyword == book.isbn]
        return results

    def __len__(self):  # number of books in library
        return len(self.books)

    def __str__(self):
        return f"Library: {self.name} | Books: {len(self.books)} | Members: {len(self.members)}"
    

# ------------------ Demo ------------------
if __name__ == "__main__":
    library = Library("City Library")

    # Librarian adds books
    librarian = Librarian("Alice", "M001", "E101")
    book1 = Book("Python Programming", "John Doe", "123")
    book2 = Book("Data Science 101", "Jane Smith", "456")

    print(librarian.add_book(library, book1))
    print(librarian.add_book(library, book2))

    # Add member
    member = Member("Bob", "M002")
    library.members.append(member)

    # Borrow/return
    print(member.borrow_book(book1, library))
    print(member.borrow_book(book1, library))  # already borrowed
    print(member.return_book(book1, library))

    # Search
    results = library.search_book("Python")
    print("Search Results:", [str(book) for book in results])

    # Print Library info
    print(library)
