def print_diamond(n):
    if n == 1:
        print("Cannot do this")
        return

    # Upper half of the diamond
    for i in range(1, n + 1):
        print(" " * (n - i), end="")
        for j in range(1, 2 * i):
            print(j, end="")
        print()

    for i in range(n - 1, 0, -1):
        print(" " * (n - i), end="")
        for j in range(1, 2 * i):
            print(j, end="")
        print()

try:
    n = int(input("Enter a number: "))
    print_diamond(n)
except ValueError:
    print("Please enter a valid integer.")
