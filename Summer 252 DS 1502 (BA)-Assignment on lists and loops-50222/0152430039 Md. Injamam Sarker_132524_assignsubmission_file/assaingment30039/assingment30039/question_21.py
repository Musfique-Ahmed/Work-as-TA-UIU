N = int(input("Enter the size of the identity matrix: "))

for i in range(N):
    for j in range(N):
        if i == j:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()
