n=int(input())
num=list(map(int,(input().split())))
newlist=[]
for i in num:
    if i not in newlist:
        newlist.append(i)
if len(newlist)<2:
    print("N/A")
else:
    maxlist=newlist[0]
    minlist=newlist[0]
    for i in  newlist:
        if minlist<i<maxlist:
            maxlist=i
    print(maxlist)




























n = int(input("enter a number:"))
max_number=0
z=[]
for i in  range(n):
    n = int(input())
    z.append(n)
    if n>max_number:
        max_number = n
        
z.remove(max_number)
for i in z:
    if  i>max_number:
        max_number=i
    else:
        max_number = 0
if max_number == 0:
    print("NA")
else:
    print("maximum is ", max_number)
    
    
    
    