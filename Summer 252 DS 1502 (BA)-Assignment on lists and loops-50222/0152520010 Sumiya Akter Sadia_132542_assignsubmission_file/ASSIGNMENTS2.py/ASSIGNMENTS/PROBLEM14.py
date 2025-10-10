list__=list(map(int,input("Jersey numbers: ").split()))
duplicates=[]
for i in range(len(list__)):
    count=0
    for j in range(len(list__)):
        if list__[i]==list__[j]:
            count+=1
    if count>1 and list__[i]not in duplicates:
        duplicates.append(list__[i])        


if duplicates:
    print("Duplicate jersey numbers: ",*duplicates)
else:
    print("No duplicates")    