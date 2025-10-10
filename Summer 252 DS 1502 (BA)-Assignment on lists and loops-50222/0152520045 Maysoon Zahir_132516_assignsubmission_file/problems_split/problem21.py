n = int(input("Enter size: "))
for i in range(n):
    for j in range(n):
        print(1 if i==j else 0, end=" ")
    print()
