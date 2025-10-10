matrix_a = []
matrix_b = []
matrix_c = []


print("Enter Matrix A")
for i in range(2):
    a = list(map(int, input().split()))
    matrix_a.append(a)

print("Enter Matrix B")
for i in range(3):
    b = list(map(int, input().split()))
    matrix_b.append(b)

# for i in range(len(matrix_a[0])*len(matrix_b)):

for a in range(len(matrix_a[0])):
    for b in range(len(matrix_b)):
        c = matrix_a[a][a]*matrix_b[b][b] + matrix_a[a][a+1]*matrix_b[b+1][b] + matrix_a[a][a+2]*matrix_b[b+2-1][b]
        matrix_c.append(c)

print(matrix_c)

#Not done yet