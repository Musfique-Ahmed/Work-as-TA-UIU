my_dict = {}
pairs = input("Enter the pairs in spaces : ")
for i in pairs.split() :
   key,value = i.split(":")
   my_dict[key]=int(value)
max_num = 0
for i in my_dict :
  
    if my_dict[i]>max_num :
        max_num =my_dict[i] 
print(f"Maximum Value : {max_num}")
for j in my_dict :
    min_number = my_dict[j]
    break 
for j in my_dict :
    if min_number>my_dict[j]:
        min_number = my_dict[j]
print(f"Minimum Value : {my_dict[j]}")