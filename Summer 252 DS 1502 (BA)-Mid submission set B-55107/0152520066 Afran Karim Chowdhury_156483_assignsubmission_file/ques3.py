N = int(input("enter the amount of integers : "))
num_list = list(map(int,input("Enter the separated numbers : ").split()))
max_amount = 0
for i in num_list:
    count = 0
    for j in num_list:
        if i == j :
            count+=1
            if count>max_amount:
               max_amount = count
print(i,max_amount)

            
            
        