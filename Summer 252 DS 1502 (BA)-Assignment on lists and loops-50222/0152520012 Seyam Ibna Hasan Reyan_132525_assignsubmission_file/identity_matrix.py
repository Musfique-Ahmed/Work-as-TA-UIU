num = int(input())

for i in range(num):
    for j in range(num):
        if i == j:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()
