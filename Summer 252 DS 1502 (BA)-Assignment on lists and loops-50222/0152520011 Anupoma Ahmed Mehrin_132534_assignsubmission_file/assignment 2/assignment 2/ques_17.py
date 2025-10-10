N = int(input("Enter the height of the triangle: "))

row = 1

while row <= N:
    col = 1
    while col <= row:
        print("*", end="")
        col += 1
    print()
    row += 1
