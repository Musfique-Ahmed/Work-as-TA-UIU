x, y = map(int, input().split())

if y <= x:
    print("Invalid input: y must be greater than x")
else:
    for i in range(x, y + 1):
        print(i ** 2,end=" ")
    print("END")

