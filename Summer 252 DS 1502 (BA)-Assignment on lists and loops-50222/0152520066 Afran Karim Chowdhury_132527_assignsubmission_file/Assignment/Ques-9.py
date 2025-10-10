N = int(input())

a, b = 1, 1
i = 0
while i < N:
    print(a, end=" ")
    a, b = b, a + b
    i += 1
