#problem 21
N = int(input("Enter an integer number: "))
for i in range(N):
    for j in range(N):
        if i == j :
            print(1,end=" ")
        else:
            print(0,end=" ")
    print()