#problem 22
print("Enter elements of Matrix A (3x2):")

A = []
print("Enter the matrix row by row")
for i in range(2):
    row = list(map(int, input("Enter the elements of each row: ").split()))
    A.append(row)

print("\nEnter elements of Matrix B (2x3):")
B = []
print("Enter the matrix row by row")
for i in range(3):
    row = list(map(int, input("Enter the elements of each row: ").split()))
    B.append(row)

C = [[0 for _ in range(3)] for _ in range(2)]

for i in range(2):        
    for j in range(2):    
        for k in range(3):  
            C[i][j] += A[i][k] * B[k][j]


for row in C:
    print(row[0],row[1])

