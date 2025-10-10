n = int(input()) #20


row = 1
while row <= n:
    
    num = row
    while num >= 1:
        print(num, end="")
        num -= 1

    
    num = 2
    while num <= row:
        print(num, end="")
        num += 1

    print()
    row += 1

row = n - 1
while row >= 1:
    
    num = row
    while num >= 1:
        print(num, end="")
        num -= 1

    num = 2
    while num <= row:
        print(num, end="")
        num += 1

    print()
    row -= 1

