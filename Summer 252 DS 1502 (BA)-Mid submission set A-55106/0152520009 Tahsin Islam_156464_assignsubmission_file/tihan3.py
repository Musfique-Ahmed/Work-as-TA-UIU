n=int(input())
num=list(map(int,(input().split())))
newlist=[]
for i in num:
    if i not in newlist:
        newlist.append(i)
if len(newlist)<2:
    print("N/A")
else:
    x=newlist[0]
    y=newlist[0]
    for i in newlist:
        if y<i<x:
            x=i
    print(x)