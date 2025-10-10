#This part takes user input for the matrix
matrix = []
row = int(input("Enter a number for row: "))
column = int(input("Enter a number for column: "))


for i in range(1, row+1):
    r = list(map(int, input().split()))
    if len(r) == column:
        matrix.append(r)
    else:
        print(f"You must enter exactly {column} numbers. Try again.")


#This part is about the transpose of a matrix
transpose_matrix = []
transpose_row = column
transpose_column = row

for i in range(transpose_row):
    t_r = []
    for j in range(transpose_column):
        t_r.insert(j, matrix[j][i])
    transpose_matrix.append(t_r)


#Transpose a matrix using a for loop
for i in range(len(transpose_matrix)):
    for j in range(len(transpose_matrix[0])):
        print(transpose_matrix[i][j], end=" ")
    print("")


#Done