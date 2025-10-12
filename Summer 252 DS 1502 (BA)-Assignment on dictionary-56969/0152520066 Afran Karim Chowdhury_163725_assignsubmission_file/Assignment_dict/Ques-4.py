my_dict1={}
my_dict2={}
pairs = input("Enter the (key:value) pairs in spaces : ")
for i in pairs.split() :
    key,value = i.split(":")
    if value.isdigit():
        value = int(value)
    my_dict1[key]=value
pairs2 = input("Enter the (key:value) pairs in spaces : ")
for j in pairs2.split() :
    key,value = j.split(":")
    if value.isdigit():
        value = int(value)
    my_dict2[key]=value
merged_dict = my_dict1 | my_dict2
print(merged_dict)