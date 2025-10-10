N = int(input("Enter the height of the triangle: "))

row = N

while row >= 1:
    col = 1
    while col <= row:
        print("*", end="")
        col += 1
    print()
    row -= 1
