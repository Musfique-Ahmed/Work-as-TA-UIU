N = int(input("Enter size of square matrix: "))
matrix = []
for _ in range(N):
    row = list(map(int, input().split()))
    matrix.append(row)
major_sum = 0
minor_sum = 0
for i in range(N):
    major_sum += matrix[i][i]             
    minor_sum += matrix[i][N - 1 - i]     
print("Majorsum:", major_sum)
print("Minorsum:", minor_sum)
if major_sum > minor_sum:
    print("Majoraligned")
elif minor_sum > major_sum:
    print("Minoraligned")
else:
    print("Balanced")
