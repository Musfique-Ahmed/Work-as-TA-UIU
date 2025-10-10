n=int(input().strip())
li=list(map(int,input().split()))


b=li[0]
a=li[0]

count1=1
count2=1
for i in range(1,n):
    if li[i]== a:
        count2+=1
    else:
        if count2>count1:
            count1=count2
            b=a
            a=li[i]
            count2+=1
        
        
if count2>count1:
    count1=count2
    b=a  
print(b,count2)    