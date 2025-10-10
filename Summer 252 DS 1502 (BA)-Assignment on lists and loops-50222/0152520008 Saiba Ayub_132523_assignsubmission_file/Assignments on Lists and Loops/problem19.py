#problem 19
N = int(input("Enter an integer number: "))

for i in range(1,N+1):
    for j in range(i):
        print(i**2, end=" ")
    print()