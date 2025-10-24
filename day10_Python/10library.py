# Library catalog: {book_id: {"title": ..., "author": ..., "copies": ...}}
library = {
    101: {"title": "1984", "author": "George Orwell", "copies": 3},
    102: {"title": "To Kill a Mockingbird", "author": "Harper Lee", "copies": 2},
    103: {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "copies": 0},
}

# Add new book
def add_book(book_id, title, author, copies):
    if book_id in library:
        print(f"Book ID {book_id} already exists.")
    else:
        library[book_id] = {"title": title, "author": author, "copies": copies}
        print(f"Added book '{title}' by {author}.")

# Borrow a book: reduce copies by 1 if available
def borrow_book(book_id):
    book = library.get(book_id)
    if book:
        if book["copies"] > 0:
            book["copies"] -= 1
            print(f"Borrowed '{book['title']}'. Copies left: {book['copies']}")
            # Delete book if copies become 0
            if book["copies"] == 0:
                del library[book_id]
                print(f"All copies of '{book['title']}' borrowed out. Book removed from catalog.")
        else:
            print(f"No copies of '{book['title']}' available to borrow.")
    else:
        print("Book not found.")

# Return a book: increase copies by 1
def return_book(book_id):
    book = library.get(book_id)
    if book:
        book["copies"] += 1
        print(f"Returned '{book['title']}'. Copies now: {book['copies']}")
    else:
        print("Book not found in catalog.")

# Display all available books using .items()
def display_books():
    if not library:
        print("No books available in the library.")
        return
    print("\nAvailable Books:")
    for book_id, info in library.items():
        print(f"ID: {book_id}, Title: {info['title']}, Author: {info['author']}, Copies: {info['copies']}")

# Example usage
display_books()
borrow_book(102)
borrow_book(103)  # No copies available
return_book(101)
add_book(104, "Brave New World", "Aldous Huxley", 4)
display_books()
