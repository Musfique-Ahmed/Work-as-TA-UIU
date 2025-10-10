N, M = map(int, input().split())
matrix = []
for i in range(N):
    row = list(map(int, input().split()))
    matrix.append(row)
for row in matrix:
    print(max(row))
