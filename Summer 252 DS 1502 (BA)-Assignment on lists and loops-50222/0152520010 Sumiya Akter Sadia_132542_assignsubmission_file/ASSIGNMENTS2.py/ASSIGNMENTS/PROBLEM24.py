matrix=[]
for i in range(4):
    row=list(map(int,input().split()))
    matrix.append(row)
rows=len(matrix)
cols=len(matrix[0])

for j in range(cols):
    for i in range(rows):
        print(matrix[i][j],end=" ")
    print()    
