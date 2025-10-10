list_=list(map(int,input("Enter the numbers: ").split()))
if len(list_)==1:
    print("Cannot do this")
else:
    even_sum=0
    odd_sum=0
    for i in range(len(list_)):
     if i%2==0:
        even_sum+=list_[i]
     else:
        odd_sum+=list_[i]    
    
    print("Even index sum: ",even_sum)
    print("Odd index sum: ",odd_sum)