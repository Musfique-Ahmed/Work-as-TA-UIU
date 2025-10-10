n = int(input("Enter size: "))
mat = [list(map(int, input().split())) for _ in range(n)]
major = sum(mat[i][i] for i in range(n))
minor = sum(mat[i][n-i-1] for i in range(n))
print("Major sum:", major)
print("Minor sum:", minor)
if major > minor:
    print("Major aligned")
elif minor > major:
    print("Minor aligned")
else:
    print("Balanced")
