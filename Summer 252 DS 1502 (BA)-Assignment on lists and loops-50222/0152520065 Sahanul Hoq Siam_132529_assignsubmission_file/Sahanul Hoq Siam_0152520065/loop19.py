n = int(input())

row = 1
while row <= n:
    col = 1
    square = row * row
    while col <= row:
        if col < row:
            print(square, end=" ")
        else:
            print(square, end="")
        col += 1
    print()  
    row += 1
        
    