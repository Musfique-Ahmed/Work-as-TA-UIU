print("Enter Matrix A (3x2):")
A = [list(map(int, input().split())) for _ in range(3)]
print("Enter Matrix B (2x3):")
B = [list(map(int, input().split())) for _ in range(2)]
result = [[0]*len(B[0]) for _ in range(len(A))]
for i in range(len(A)):
    for j in range(len(B[0])):
        for k in range(len(B)):
            result[i][j] += A[i][k]*B[k][j]
for row in result:    print(*row)
