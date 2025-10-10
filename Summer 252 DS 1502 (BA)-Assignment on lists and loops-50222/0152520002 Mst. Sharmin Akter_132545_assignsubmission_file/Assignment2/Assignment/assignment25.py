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

n = len(matrix)

major_sum = sum(matrix[i][i] for i in range(n))
minor_sum = sum(matrix[i][n - 1 - i] for i in range(n))

print("Major diagonal sum:", major_sum)
print("Minor diagonal sum:", minor_sum)

if major_sum > minor_sum:
    print("Major aligned")
elif minor_sum > major_sum:
    print("Minor aligned")
else:
    print("Balanced")
