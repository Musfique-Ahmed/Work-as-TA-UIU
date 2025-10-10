n = int(input()) #21

row = 0
while row < n:
    col = 0
    while col < n:
        if row == col:
            print(1, end=" ")
        else:
            print(0, end=" ")
        col += 1
    print()
    row += 1