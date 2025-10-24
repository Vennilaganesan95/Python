# Library Book Management

# Step 1: Store each branch’s book list as a set
branch_a_books = {"The Hobbit", "1984", "To Kill a Mockingbird", "Dune"}
branch_b_books = {"Dune", "Pride and Prejudice", "1984", "The Great Gatsby"}

print("Branch A Books:", branch_a_books)
print("Branch B Books:", branch_b_books)

# Step 2: Use union() to find all available books
all_books = branch_a_books.union(branch_b_books)
print("\nAll Available Books (Union):", all_books)

# Step 3: Use intersection() to find common books
common_books = branch_a_books.intersection(branch_b_books)
print("Common Books (Intersection):", common_books)

# Step 4: Use difference() to find books only in one branch
only_branch_a = branch_a_books.difference(branch_b_books)
only_branch_b = branch_b_books.difference(branch_a_books)
print("Books ONLY in Branch A (Difference):", only_branch_a)
print("Books ONLY in Branch B (Difference):", only_branch_b)
