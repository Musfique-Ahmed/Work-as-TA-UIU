N, M = map(int, input().split())

for _ in range(N):
    row = list(map(int, input().split()))
    
    row_max = row[0]
    for j in range(1, M):
        if row[j] > row_max:
            row_max = row[j]
    
print(row_max) 
