
        
def diamond_pattern(N):
    for i in range(1, N + 1):
        print(" " * (N - i), end=" ")
        
        for j in range(i, 0, -1):
            print(j, end=" ")
        
        for j in range(2, i + 1):
            print(j, end=" ")
        
        print()  
    
    for i in range(N - 1, 0, -1):
        print(" " * (N - i), end=" ")
        
        for j in range(i, 0, -1):
            print(j, end=" ")
        for j in range(2, i + 1):
            print(j, end=" ")
        
        print()

N = int(input("Enter N: "))
diamond_pattern(N)