user=int(input("enter a number:"))
sesh=0
reverse_num=[]
while user>0:
    sesh=user%10 
    reverse_num.append(sesh)
    user+=1
    print(reverse_num)
