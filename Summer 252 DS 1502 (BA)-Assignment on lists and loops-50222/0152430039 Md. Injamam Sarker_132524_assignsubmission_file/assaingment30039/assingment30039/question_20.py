
N = int(input("Enter the number of rows for the diamond: "))


for i in range(1, N + 1):
    
    for j in range(N - i):
        print(" ", end="")
    
    for k in range(1, i + 1):
        print(k, end="")
    
    for l in range(i - 1, 0, -1):
        print(l, end="")
    
    print()


for i in range(N - 1, 0, -1):
    
    for j in range(N - i):
        print(" ", end="")
    
    for k in range(1, i + 1):
        print(k, end="")
    
    for l in range(i - 1, 0, -1):
        print(l, end="")
    
    print()
