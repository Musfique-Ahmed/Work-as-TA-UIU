n= int(input().strip())
list= list(map(int,input().split()))

li1= list[0]
count1= 1
li2= list[0]
count2= 1

for i in range(1, n):
    if list[i]==li2:
        count2+=1
    else:
        if count2>count1:
          count1= count2
          li1= li2
          list2= list[i]
          count2+=1
         
if count2>count1:
    copunt1= count2
    li1 = li2
print(li2,count1)
            