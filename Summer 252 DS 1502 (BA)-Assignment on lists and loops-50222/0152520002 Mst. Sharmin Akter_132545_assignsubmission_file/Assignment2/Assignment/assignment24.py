matrix = []
try:
    while True:
        line = input()
        if not line:
            break
        row = list(map(int, line.split()))
        matrix.append(row)
except EOFError:
    pass

N = len(matrix)
M = len(matrix[0]) if N > 0 else 0

for j in range(M):
    for i in range(N):
        print(matrix[i][j], end=" ")
    print()
