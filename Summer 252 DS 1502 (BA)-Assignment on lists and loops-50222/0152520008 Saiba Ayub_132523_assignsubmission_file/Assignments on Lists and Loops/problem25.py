#problem 25
N = int(input("Enter size of square matrix: "))

matrix = []
print("Enter the matrix row by row:")
for i in range(N):
    row = list(map(int, input().split()))
    while len(row) != N: 
        row = list(map(int, input().split()))
    matrix.append(row)

major_sum = 0   
minor_sum = 0   
for i in range(N):
    major_sum += matrix[i][i]
    minor_sum += matrix[i][N - i - 1]
print("Major sum:",major_sum)
print("Minor sum:",minor_sum)

if major_sum > minor_sum:
    print("Major aligned")
elif minor_sum > major_sum:
    print("Minor aligned")
else:
    print("Balanced")