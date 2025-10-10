#problem 23
N = int(input("Enter number of rows: "))
M = int(input("Enter number of columns: "))

matrix = []
print("Enter the matrix row by row")
for i in range(N):
    row = list(map(int, input("Enter elements for each row: ").split()))
    while len(row)!= M:
        row = list(map(int, input("Enter elements for each row: ").split()))
    matrix.append(row)

for i in range(N):
    max_in_row = max(matrix[i])
    print(max_in_row)