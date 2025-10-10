n = int(input("Enter the elements of the list: "))
lst = list(map(int,input("Enter the numbers: ").split()))
maxi = 0


for i in range(len(lst)):
    if lst[i]>maxi:
        maxi = lst[i]            
second = 0  
  
for i in range(len(lst)):
    if lst[i]<maxi and lst[i]>second:
        second= lst[i]
    elif second == 0: 
        second = "NA"  
print(second)
