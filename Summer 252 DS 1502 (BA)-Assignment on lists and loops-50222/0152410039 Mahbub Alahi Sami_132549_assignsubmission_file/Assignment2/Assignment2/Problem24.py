# Read matrix (4x4 in this example)
print("Enter a 4x4 matrix (4 rows of 4 integers each):")
matrix = []
for _ in range(4):
    row = list(map(int, input().split()))
    matrix.append(row)

# Transpose the matrix
transpose = []
for j in range(4):  # columns become rows
    new_row = []
    for i in range(4):  # rows become columns
        new_row.append(matrix[i][j])
    transpose.append(new_row)

# Print transpose
for row in transpose:
    print(*row)