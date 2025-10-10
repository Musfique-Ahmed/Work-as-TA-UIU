def input_matrix(rows, cols, name):
    print(f"Enter Matrix {name}:")
    matrix = []
    for _ in range(rows):
        row = list(map(int, input().split()))
        matrix.append(row)
    return matrix

A = input_matrix(3, 2, "A")
B = input_matrix(2, 3, "B")
result = [[0 for _ in range(2)] for _ in range(2)]

for i in range(2):
    for j in range(2):
        for k in range(2):
            result[i][j] += A[i][k] * B[k][j]

for row in result:
    print("".join(map(str, row)))
