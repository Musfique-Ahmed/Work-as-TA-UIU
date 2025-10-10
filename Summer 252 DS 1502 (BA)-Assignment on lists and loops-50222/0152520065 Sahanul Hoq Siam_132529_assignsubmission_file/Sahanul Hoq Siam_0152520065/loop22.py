print("Enter Matrix A:")
A = []
for i in range(2):
    row = list(map(int, input().split()))
    A.append(row)

print("Enter Matrix B:")
B = []
for i in range(3):
    row = list(map(int, input().split()))
    B.append(row)

result = [[0, 0],
          [0, 0]]

for i in range(2):        
    for j in range(2):    
        for k in range(3):  
            result[i][j] += A[i][k] * B[k][j]

for row in result:
    print(*row)