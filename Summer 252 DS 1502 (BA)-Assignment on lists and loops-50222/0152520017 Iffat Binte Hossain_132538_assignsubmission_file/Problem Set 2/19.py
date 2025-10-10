N= int(input("Enter the number: "))
square= 0

for i in range(1, N + 1):
    square= i*i
    for j in range(i):
        print(square, end=' ')
    print()