x = int(input())
y = int(input())

if y > x:
    for i in range(x, y + 1):
        print(i * i, end=" ")
print("END")
