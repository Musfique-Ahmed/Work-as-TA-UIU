# Input Matrix A (3x2)
A = []
for _ in range(3):
    row = list(map(int, input().split()))
    A.append(row)

# Input Matrix B (2x3)
B = []
for _ in range(2):
    row = list(map(int, input().split()))
    B.append(row)

# Initialize result matrix (3x3)
result = []
for i in range(3):
    result_row = []
    for j in range(3):
        sum = 0
        for k in range(2):
            sum = sum + A[i][k] * B[k][j]
        result_row.append(sum)
    result.append(result_row)

# Print result matrix
for row in result:
    print(" ".join(map(str, row)))