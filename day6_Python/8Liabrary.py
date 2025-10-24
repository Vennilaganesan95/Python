# Global dictionary to store books and their details
library_books = {
    "Harry Potter": {"status": "available", "borrower": None, "due_date": None},
    "The Hobbit": {"status": "available", "borrower": None, "due_date": None},
    "Python 101": {"status": "available", "borrower": None, "due_date": None}
}


# Function to issue a book
def issue_book(book_name, borrower, borrow_days=14, **details):
    global library_books

    # Inner function to validate book existence
    def validate_book(name):
        return name in library_books

    if not validate_book(book_name):
        print(f"Book '{book_name}' not found in library.")
        return

    if library_books[book_name]["status"] == "borrowed":
        print(f"Book '{book_name}' is already borrowed.")
        return

    library_books[book_name].update({
        "status": "borrowed",
        "borrower": borrower,
        "due_date": f"In {borrow_days} days",
        **details
    })
    print(f"Book '{book_name}' issued to {borrower} for {borrow_days} days.")


# Function to return a book
def return_book(book_name):
    global library_books
    if book_name in library_books and library_books[book_name]["status"] == "borrowed":
        library_books[book_name].update({
            "status": "available",
            "borrower": None,
            "due_date": None
        })
        print(f"Book '{book_name}' has been returned.")
    else:
        print(f"Book '{book_name}' is not currently borrowed.")


# Function to search for a book
def search_book(book_name):
    global library_books

    # Inner function to validate book existence
    def validate_book(name):
        return name in library_books

    if validate_book(book_name):
        print(f"{book_name} → {library_books[book_name]}")
        return library_books[book_name]
    else:
        print(f"Book '{book_name}' not found.")
        return None


# Example usage
issue_book("Harry Potter", "Alice", 21, condition="New", location="Shelf A3")
issue_book("The Hobbit", "Bob")  # uses default borrow period
search_book("Harry Potter")

return_book("Harry Potter")
search_book("Harry Potter")
