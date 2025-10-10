num = int(input())

a = 1
b = 1

for i in range(num):
    if i < 2:
        print(1, end=" ")
    else:
        c = a + b
        print(c, end=" ")
        a = b
        b = c
