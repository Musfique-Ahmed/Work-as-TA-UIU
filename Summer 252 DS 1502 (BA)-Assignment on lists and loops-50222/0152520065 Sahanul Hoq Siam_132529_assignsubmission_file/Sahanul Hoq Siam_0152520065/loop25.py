n = int(input("Enter matrix size: ")) #25
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)
major_sum = 0
minor_sum = 0

i = 0
while i < n:
    major_sum += matrix[i][i]           
    minor_sum += matrix[i][n - 1 - i]   
    i += 1
print("Major sum:", major_sum)
print("Minor sum:", minor_sum)
if major_sum > minor_sum:
    print("Major aligned")
elif minor_sum > major_sum:
    print("Minor aligned")
else:

    print("Balanced")
