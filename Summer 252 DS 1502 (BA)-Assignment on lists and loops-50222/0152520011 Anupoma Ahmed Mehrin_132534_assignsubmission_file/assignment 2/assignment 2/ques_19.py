N = int(input("Enter the height of the triangle: "))
row = 1

while row <= N:
    square = row * row
    
    col = 1
    while col <= row:
        print(square, end=" ")
        col += 1
    
    print()
    row += 1
