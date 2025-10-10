def input_matrix(rows, cols, name):
    print(f"Enter Matrix {name}")
    matrix = []
    for _ in range(rows):
        row = list(map(int, input().split()))
        matrix.append(row)
    return matrix

rows_A, cols_A = 2, 3
rows_B, cols_B = 3, 2

A = input_matrix(rows_A, cols_A, "A")
B = input_matrix(rows_B, cols_B, "B")

result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

for i in range(rows_A):
    for j in range(cols_B):
        for k in range(cols_A):
            result[i][j] += A[i][k] * B[k][j]

for row in result:
    print(" ".join(map(str, row)))
