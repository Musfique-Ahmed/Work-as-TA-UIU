# Take N (rows) and M (columns) as input
N, M = map(int, input().split())

# Initialize matrix
matrix = []

# Take matrix input row by row
for i in range(N):
    row = list(map(int, input().split()))
    matrix.append(row)

# Print maximum of each row
for row in matrix:
    print(max(row))
