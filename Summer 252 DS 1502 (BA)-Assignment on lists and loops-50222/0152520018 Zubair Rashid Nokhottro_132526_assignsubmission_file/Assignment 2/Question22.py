print("Enter Matrix A (3x2):")
A = [list(map(int, input().split())) for _ in range(3)]
print("Enter Matrix B (2x3):")
B = [list(map(int, input().split())) for _ in range(2)]
C = [[0, 0], [0, 0]]

for i in range(2):       
    for j in range(2):  
        for k in range(2):   
            C[i][j] += A[i][k] * B[k][j]
print("Result (2x2):")
for row in C:
    print(*row)