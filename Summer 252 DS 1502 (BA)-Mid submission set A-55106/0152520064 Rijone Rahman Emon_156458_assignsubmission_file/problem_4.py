number = int(input("Enter a number: "))

for x in range(1, number+1):
    for xa in range(1, number+1):
        print(x*xa, end=" ")
    print()