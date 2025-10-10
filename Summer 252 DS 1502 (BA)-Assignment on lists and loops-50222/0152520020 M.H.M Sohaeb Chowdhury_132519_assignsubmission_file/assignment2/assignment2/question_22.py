A = []
for i in range(3):
    row = list(map(int, input().split()))
    A.append(row)

B = []
for i in range(2):
    row = list(map(int, input().split()))
    B.append(row)

result = [[0 for _ in range(3)] for _ in range(3)]

for i in range(3):
    for j in range(3):
        for k in range(2):
            result[i][j] += A[i][k] * B[k][j]

for i in range(2):
    for j in range(2):
        print(result[i][j], end=" ")
    print()
