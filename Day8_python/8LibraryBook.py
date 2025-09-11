# Library Book Catalog

books = []  # each book as a dictionary: {"title": ..., "author": ...}

def display_books(book_list):
    if not book_list:
        print("📚 No books found.")
    else:
        print("\n📖 Books in Catalog:")
        for i, book in enumerate(book_list, start=1):
            print(f"{i}. '{book['title']}' by {book['author']}")

while True:
    print("\n--- Library Book Catalog ---")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Update Book Title")
    print("4. Search Book by Title")
    print("5. Display Total & Sorted Books")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":  # Add book
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        books.append({"title": title, "author": author})
        print(f"✅ Book '{title}' by {author} added.")

    elif choice == "2":  # Remove book
        display_books(books)
        if books:
            try:
                index = int(input("Enter book number to remove: ")) - 1
                removed = books.pop(index)
                print(f"🗑 Removed '{removed['title']}' by {removed['author']}.")
            except (ValueError, IndexError):
                print("⚠ Invalid selection.")

    elif choice == "3":  # Update title
        display_books(books)
        if books:
            try:
                index = int(input("Enter book number to update title: ")) - 1
                new_title = input("Enter new title: ")
                old_title = books[index]['title']
                books[index]['title'] = new_title
                print(f"✏ Updated title from '{old_title}' to '{new_title}'.")
            except (ValueError, IndexError):
                print("⚠ Invalid selection.")

    elif choice == "4":  # Search book by title
        search_title = input("Enter book title to search: ").lower()
        found_books = [book for book in books if search_title in book['title'].lower()]
        if found_books:
            print(f"\n🔍 Search Results for '{search_title}':")
            display_books(found_books)
        else:
            print("❌ No books matched your search.")

    elif choice == "5":  # Display total and sorted
        print(f"\n📊 Total books: {len(books)}")
        sorted_books = sorted(books, key=lambda x: x['title'].lower())
        print("📚 Books sorted by title:")
        display_books(sorted_books)

    elif choice == "6":  # Exit
        print("👋 Exiting Library Book Catalog.")
        break

    else:
        print("⚠ Invalid choice. Please select 1-6.")
