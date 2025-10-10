n, m = map(int, input("Enter rows cols: ").split())
mat = [list(map(int, input().split())) for _ in range(n)]
trans = [[mat[i][j] for i in range(n)] for j in range(m)]
for row in trans:
    print(*row)
