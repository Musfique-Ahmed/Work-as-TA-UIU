A=[]
print("Enter Matrix A: ")
for _ in range(2):
    A.append(list(map(int,input().split())))

B=[]    
print("Enter Matrix B: ")
for _ in range(3):
    B.append(list(map(int,input().split())))

result=[[0]*3 for _ in range(2)]    
for i in range(2):
    for j in range(2):
        for k in range(3):
            result[i][j]+=A[i][k]*B[k][j]
for row in result:
    print(row[0],row[1])            