numbers=int(input())
N=list(map(int,(input().split())))
total=0
for i in (N):
    total=total+i
average=total/numbers
print(average)