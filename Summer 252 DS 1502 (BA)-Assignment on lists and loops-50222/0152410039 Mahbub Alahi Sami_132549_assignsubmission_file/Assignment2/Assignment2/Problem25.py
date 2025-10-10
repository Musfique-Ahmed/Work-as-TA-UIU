print("Enter a 3x3 matrix (3 rows of 3 integers each):")
matrix = []
for i in range(3):
    row = list(map(int, input().split()))
    matrix.append(row)

# Calculate sums
major_sum = 0
minor_sum = 0

for i in range(3):
    major_sum += matrix[i][i]          # major diagonal
    minor_sum += matrix[i][2 - i]      # minor diagonal

# Print results
print("Major sum:", major_sum)
print("Minor sum:", minor_sum)

if major_sum > minor_sum:
    print("Major aligned")
elif minor_sum > major_sum:
    print("Minor aligned")
else:
    print("Balanced")