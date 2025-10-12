my_dict = {}
pairs = input("Enter the (key:value) pairs in spaces : ")
for i in pairs.split() :
    key,value = i.split(":")

    if value.lower() == "none":
      value = None

    my_dict[key]=value
for j in my_dict :
   if my_dict[j] is None :
      del my_dict[j]
print(my_dict)