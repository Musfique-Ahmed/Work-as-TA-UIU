matrix=[]
for _ in range(3):
    matrix.append(list(map(int,input().split())))

n=len(matrix)    
major_sum=sum(matrix[i][i] for i in range(n))
minor_sum=sum(matrix[i][n-1-i] for i in range(n))

print("Major sum: ",major_sum)
print("Minor sum: ",minor_sum)

if major_sum>minor_sum:
    print("Major aligned")
elif minor_sum>major_sum:
    print("Minor aligned")   
else:
    print("Balanced")     
    