row=int(input("enter a number for row")) #24

column=int(input("enter a number for column"))
matrix=[]
transpose_matrix=[]

for i in range(1,row+1):
    d=list(map(int,input().split()))

    if len(d)==column:
        matrix.append(d)

    else:
        print(f"you must entered exactly{column}number,tryagain.")

transpose_row=column
transpose_column=row
for i in range(1,transpose_row+1):
    n_d=[]
    for k in range(transpose_column):
        n_d.insert(k,matrix[k][i-1])
    transpose_matrix.append(n_d)
print(transpose_matrix)