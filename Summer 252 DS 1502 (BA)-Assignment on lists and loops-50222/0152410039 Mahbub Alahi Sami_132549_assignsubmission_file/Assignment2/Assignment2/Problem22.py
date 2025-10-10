
A = []
for i in range(2):
    row = list(map(int, input("Enter Matrix A (2x3):").split()))
    A.append(row)

B = []
for i in range(3):
    row = list(map(int, input("Enter Matrix B (3x2):").split()))
    B.append(row)


C = [[0, 0],
     [0, 0]]


for i in range(2):          
    for j in range(2):      
        for k in range(3):  
            C[i][j] += A[i][k] * B[k][j]


print("Resultant Matrix (2x2):")
for row in C:
    print(*row)