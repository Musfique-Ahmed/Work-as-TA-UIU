n, m = map(int, input("Enter rows cols: ").split())
mat = [list(map(int, input().split())) for _ in range(n)]
for row in mat:
    print(max(row))
