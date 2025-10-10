N, M = map(int, input().split())
matrix = []
for i in range(N):
    row = list(map(int, input().split()))
    matrix.append(row)
transpose = []
for j in range(M):   
    new_row = []
    for i in range(N): 
        new_row.append(matrix[i][j])
    transpose.append(new_row)
for row in transpose:
    print(*row)
