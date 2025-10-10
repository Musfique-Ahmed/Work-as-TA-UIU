def generate_identity_matrix(n):
    if n == 1:
        print("Cannot do this")
        return

    for i in range(n):
        for j in range(n):
            if i == j:
                print("1", end=" ")
            else:
                print("0", end=" ")
        print()

try:
    n = int(input("Enter a number: "))
    generate_identity_matrix(n)
except ValueError:
    print("Please enter a valid integer.")
