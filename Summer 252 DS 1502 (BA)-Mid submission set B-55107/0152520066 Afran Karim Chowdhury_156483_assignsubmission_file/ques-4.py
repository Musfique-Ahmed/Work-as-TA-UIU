N = int(input("Enter the value : "))
for i in range(1,N):
    for j in range (N-i):
        print(" ",end=" ")
        for k in range(i):
            print("*",end=" ")
        print()               