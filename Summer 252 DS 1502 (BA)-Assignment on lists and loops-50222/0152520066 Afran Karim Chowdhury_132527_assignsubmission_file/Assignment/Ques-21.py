N = int(input())

i = 0
while i < N:
    row = ""
    k = 0
    while k < N:
        if k == i:
            row += "1 "
        else:
            row += "0 "
        k += 1
    print(row)
    i += 1

