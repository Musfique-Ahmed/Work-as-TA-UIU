

N=int(input())
nums=list(map(float,input().split()))
total=0
for x in nums:
    total+=x
avg=total/N
print("Average: ",avg)    