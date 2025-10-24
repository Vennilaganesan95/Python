def solid_square(n):
    for i in range(n):
        for j in range(n):
            print("*", end=" ")
        print()

def hollow_square(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

def pyramid(n):
    for i in range(1, n + 1):
        print(" " * (n - i), end="")  # spaces
        print("* " * i)

def inverted_triangle(n):
    for i in range(n, 0, -1):
        print("* " * i)

# Main menu
print("Welcome to Pattern Printer App!")
print("1. Solid Square")
print("2. Hollow Square")
print("3. Pyramid")
print("4. Inverted Triangle")

choice = int(input("Choose a pattern (1-4): "))
size = int(input("Enter size: "))

print("\n--- Pattern Output ---\n")
if choice == 1:
    solid_square(size)
elif choice == 2:
    hollow_square(size)
elif choice == 3:
    pyramid(size)
elif choice == 4:
    inverted_triangle(size)
else:
    print("Invalid choice.")
