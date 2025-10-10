#problem 24
N = int(input("Enter number of rows: "))
M = int(input("Enter number of columns: "))

matrix = []
print("Enter the matrix row by row:")
for i in range(N):
    row = list(map(int, input("Enter elements for each row: ").split()))
    while len(row) != M:  
        row = list(map(int, input("Enter elements for row: ").split()))
    matrix.append(row)

transpose = [[0 for _ in range(N)] for _ in range(M)]

for i in range(N):
    for j in range(M):
        transpose[j][i] = matrix[i][j]

for row in transpose:
    print(*row)